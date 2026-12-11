"""Build a print volume from its manifest. Run inside the publishing environment."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from html import escape
from reader_sources import anchor as reader_anchor, fragment, validate_inputs, validate_print_scope
import json
import logging
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unicodedata
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
import pymupdf

if os.name == "nt" and shutil.which("pango-view"):
    os.environ.setdefault("WEASYPRINT_DLL_DIRECTORIES", str(Path(shutil.which("pango-view")).parent))
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[1]
PUB = ROOT / "publishing"
MD = MarkdownIt("commonmark", {"html": False}).enable("table")
read = lambda path: path.read_text(encoding="utf-8-sig")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def soup(markup):
    return BeautifulSoup(markup, "html.parser")


def render_source(path):
    source = read(path)
    tokens = MD.parse(source)
    doc = soup(MD.renderer.render(tokens, MD.options, {}))
    raw = source.splitlines(keepends=True)
    blocks = [token for token in tokens if token.type in ("fence", "code_block")]
    for token, el in zip(blocks, doc.select("pre code"), strict=True):
        if token.type == "fence":
            start, end = token.map
            require(token.content == "".join(raw[start+1:end-1]), f"Fence changed: {path}:{start+1}")
        require(el.text == token.content, f"Code changed: {path}")
        lang = token.info.strip() or "text"
        lexer = get_lexer_by_name(lang, stripnl=False, ensurenl=False)
        formatted = soup('<pre>' + highlight(token.content, lexer, HtmlFormatter(nowrap=True)) + '</pre>').pre
        require(formatted.get_text() == token.content, f"Highlight changed code: {path}")
        el.clear()
        el.extend(list(formatted.contents))
        if token.content.count("\n") <= 9:
            el.parent["class"] = "short"
    return doc, dict(blocks=len(blocks), lines=sum(t.content.count("\n") for t in blocks),
                     tables=len(doc.select("table")), rows=len(doc.select("tr")),
                     figures=len(doc.select("img")), links=len(doc.select("a")),
                     sha256=sha256(path.read_bytes()).hexdigest())


def assemble(m, sample, work):
    base = ROOT / m["source"]
    order = [p for group in m["parts"].values() for p in group]
    contents = soup(MD.render(read(base / m["contents"])))
    listed = {h.text: [a["href"] for a in h.find_next_sibling("ul").select("a")]
              for h in contents.select("h2")}
    require(list(listed.items()) == list(m["parts"].items()) and len(order) == len(set(order)),
            "Manifest differs from canonical contents")
    selection = m["sample"] if sample else order
    ids = {(base / name).resolve(): "doc-" + Path(name).stem for name in selection}
    assets = {(base / p).resolve(): f"fig-{i}" for i, p in enumerate(m["assets"])}
    require(all(p.is_file() for p in assets), "Missing required artwork")
    placements = json.loads(read(PUB / m["readerSources"])) if m.get("readerSources") else {}
    provenance = validate_inputs(placements, ROOT) if placements else {}
    all_targets = {(base / n).resolve(): "doc-" + Path(n).stem for n in order}
    all_targets.update(assets)
    audit = {n: [] for n in selection}
    for owner, group in placements.items():
        require(any(Path(n).stem == owner for n in order), f"Unknown chapter {owner}")
        for entry in group:
            all_targets[ROOT / entry["source"]] = reader_anchor(entry["source"])
    seen = set()
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    repo = m["repository"] + "/blob/" + revision + "/"
    terms = set(m["indexTerms"])
    declarations = read(ROOT / m["indexDeclarations"])
    terms.update(re.findall(r"^\s*-\s+\x60[^\n\x60(]*?\b([A-Za-z_]\w*)\(", declarations, re.M))
    match = re.compile(r"(?<![\w.])(?:" + "|".join(map(re.escape, sorted(terms, key=lambda t: (-len(t), t)))) + r")(?!\w)")
    hits = defaultdict(list)
    refs, inventory, toc, sections = {}, {}, [], []
    def resolve(doc, path, owner):
        for a in doc.select("a[href]"):
            u = urlsplit(a["href"])
            if u.scheme:
                require(u.scheme in ("http", "https"), f"Unsupported link: {u}")
                url = a["href"]
                # Declaration labels already print the exact line number.
                if path == ROOT / m["indexDeclarations"] and re.fullmatch(r"L\d+", u.fragment):
                    url = url.split("#")[0]
            else:
                dest = (path.parent / unquote(u.path)).resolve()
                require(dest.exists() and dest.is_relative_to(ROOT), f"Broken link in {path}: {a}")
                target = all_targets.get(dest)
                if dest == base / m["contents"]:
                    target = "contents"
                if target:
                    if u.fragment:
                        require(dest == ROOT / m["indexDeclarations"] and re.fullmatch(r"ch\d+", u.fragment),
                                f"Unknown section target {a}")
                        target += "-" + u.fragment
                    audit.setdefault(owner, []).append(dict(source=path.relative_to(ROOT).as_posix(),
                                                            dependency=dest.relative_to(ROOT).as_posix(),
                                                            target=target))
                    a["href"], a["class"] = "#" + target, "page-ref"
                    continue
                require(not placements, f"Unresolved reader dependency in {path}: {a}")
                url = repo + dest.relative_to(ROOT).as_posix()
            number = refs.setdefault(url, (len(refs)+1, a.get_text()))[0]
            a["href"] = f"#ref-{number}"
            a.append(soup(f"<sup>[{number}]</sup>"))
    guide = contents.find("p")
    resolve(guide, base / m["contents"], "frontmatter")
    front = read(PUB / m["frontmatter"]).format(**m, revision=revision[:12], guide=str(guide))
    for part, names in m["parts"].items():
        names = [n for n in names if n in selection]
        if not names:
            continue
        part_id = "part-" + Path(names[0]).stem
        toc.append(f'<h2><a href="#{part_id}">{escape(part)}</a></h2>')
        for i, name in enumerate(names):
            path = base / name
            doc, inventory[name] = render_source(path)
            doc_id = ids[path.resolve()]
            require(doc.h1 and doc.h1.text.startswith(path.stem + " · "), f"Number mismatch: {name}")
            if placements and name == "chapters/00.md":
                for el in doc.select("code"):
                    if el.text == "templates/platformio":
                        el.replace_with("project vừa tạo theo hướng dẫn trong chương này")
                    elif el.text == "VERSION_MANIFEST.md":
                        link = doc.new_tag("a", href="../../../VERSION_MANIFEST.md")
                        link.string = "bảng phiên bản ở phụ lục H"
                        el.replace_with(link)
            resolve(doc, path, name)
            for entry in placements.get(path.stem, []):
                addition = fragment(entry, ROOT, MD)
                resolve(addition, ROOT / entry["source"], name)
                if entry["source"] == "publishing/start-project.md":
                    doc.h1.insert_after(*list(addition.contents))
                else:
                    doc.extend(list(addition.contents))
            for j, h in enumerate(doc.select("h1,h2,h3,h4")):
                h["id"] = h.get("id", doc_id if j == 0 else f"{doc_id}-h{j}")
                if h.name in ("h1", "h2"):
                    cls = "major" if j == 0 else "minor"
                    toc.append(f'<a class="{cls}" href="#{h["id"]}">{escape(h.text)}</a>')
            for j, block in enumerate(doc.select("p, tr, li, h1, h2, h3")):
                anchor = block.get("id", f"{doc_id}-b{j}")
                block["id"] = anchor
                for term in set(match.findall(block.get_text())):
                    hits[term].append(anchor)
            for img in doc.select("img"):
                dest = (path.parent / unquote(img["src"])).resolve()
                require(dest in assets, f"Undeclared image {dest}")
                img["src"] = dest.as_uri()
                fig = doc.new_tag("figure")
                if dest not in seen:
                    fig["id"] = assets[dest]
                seen.add(dest)
                img.parent.replace_with(fig)
                fig.append(img.extract())
                caption = doc.new_tag("figcaption")
                caption.string = img["alt"]
                fig.append(caption)
            for note in doc.select("p"):
                if note.get_text(strip=True).startswith("Đối chiếu "):
                    note["class"] = "evidence"
            label = f'<div class="part" id="{part_id}">{escape(part)}</div>' if i == 0 else ""
            sections.append(f"<section>{label}{doc}</section>")
    require(sample or seen == set(assets), "Required image omitted")
    bibliography = []
    for url, (num, label) in refs.items():
        displayed = url.removeprefix(repo)
        bibliography.append(f'<p id="ref-{num}"><b>[{num}] {escape(label)}</b> · <a href="{escape(url)}">{escape(displayed)}</a></p>')
    for anchor, title in (("references", m["references"]), ("index", "Chỉ mục kỹ thuật")):
        toc.append(f'<a class="major" href="#{anchor}">{escape(title)}</a>')
    body = (front + '<nav class="toc"><h1 id="contents">Mục lục</h1>' + "".join(toc) + "</nav>" + "".join(sections)
            + f'<section class="bib"><h1 id="references">{escape(m["references"])}</h1>'
            + f'<p>Nguồn biên soạn và cập nhật tùy chọn: {escape(m["repository"])} tại bản {revision[:12]}.</p>'
            + "".join(bibliography) + '</section><section><h1 id="index">Chỉ mục kỹ thuật</h1>')
    if placements:
        markup = soup(body)
        validate_print_scope(markup, m["repository"])
        targets = {el["id"] for el in markup.select("[id]")}
        for a in markup.select("a.page-ref"):
            if a["href"][1:] not in targets:
                require(sample, f"Missing printed section: {a}")
                a.replace_with(a.get_text() + " (xem bản đầy đủ)")
        if sample:
            body = str(markup)
        report = dict(scope=selection, placements=placements, inputs=provenance, dependencies=audit,
                      result="sample" if sample else "PASS")
        (work / ("sample-reader.json" if sample else "reader-audit.json")).write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding="utf8")
    return body, hits, inventory


def verify_printed_text(body, pdf):
    """Check every content block against the PDF text layer, ignoring visual line wraps."""
    def compact(text):
        return re.sub(r"\s+", "", unicodedata.normalize("NFKC", text)).replace("\u00ad", "")
    transcript = compact("".join(page.get_text(clip=pymupdf.Rect(0, 55, 596, 788)) for page in pdf))
    # SVG text is painted in separate PDF objects after the surrounding prose.
    body_only = compact("".join(
        span["text"] for page in pdf
        for block in page.get_text("dict", clip=pymupdf.Rect(0, 54, 596, 790))["blocks"]
        for line in block.get("lines", []) for span in line["spans"] if "Book" in span["font"]))
    for chapter in soup(body).select("section"):
        if not chapter.select_one('h1[id^="doc-"]'):
            continue
        for element in chapter.select("p, pre, td, th, h1, h2, h3, h4, li, figcaption"):
            for link in element.select("a.page-ref"):
                link.append("¶")
            for segment in element.get_text().split("¶"):
                require(compact(segment) in transcript or compact(segment) in body_only,
                        f"PDF text differs in {chapter.h1.text}, {element.name}: {segment[:100]}")


def paginate(m, work, sample):
    body, hits, inventory = assemble(m, sample, work)
    style = read(PUB / "print.css")
    prefix = f'<!doctype html><html lang="vi"><meta charset="utf-8"><title>{escape(m["title"])} — {escape(m["subtitle"])}</title><style>{style}</style><body>'
    def layout(index):
        return HTML(string=prefix + body + index + "</section></body></html>", base_url=ROOT.as_uri()+"/").render()
    initial = layout("")
    def anchors(doc):
        found = {}
        for page, sheet in enumerate(doc.pages, 1):
            for key in sheet.anchors:
                found.setdefault(key, page)
        return found
    pages = anchors(initial)
    entries, letter = [], None
    for term in sorted(hits, key=str.casefold):
        targets = {}
        for key in hits[term]:
            targets.setdefault(pages[key], key)
        if term[0].upper() != letter:
            letter = term[0].upper()
            entries.append(f"<h2>{escape(letter)}</h2>")
        links = ", ".join(f'<a href="#{k}">{p}</a>' for p,k in targets.items())
        entries.append(f"<p><b>{escape(term)}</b>　{links}</p>")
    doc = layout('<div class="index">' + "".join(entries) + "</div>")
    final_pages = anchors(doc)
    require(all(final_pages[k] == p for k,p in pages.items()), "Index pagination changed")
    for page in doc.pages:
        for kind, target, *_ in page.links:
            require(kind != "internal" or target in final_pages, f"Unresolved reference: {target}")
    path = work / ("sample.pdf" if sample else "complete.pdf")
    doc.write_pdf(path)
    with pymupdf.open(path) as pdf:
        require(pdf.page_count == len(doc.pages) and pdf.get_toc(), "PDF page tree or bookmarks missing")
        verify_printed_text(body, pdf)
        fonts = set()
        for i, page in enumerate(pdf):
            words = page.get_text("words")
            require(len(words) > 2 and abs(page.rect.width-595.28)<1 and abs(page.rect.height-841.89)<1, f"Empty or non-A4 page {i+1}")
            require("\ufffd" not in page.get_text(), f"Missing glyph on page {i+1}")
            left, right = (28,17) if i%2==0 else (17,28)
            for x0,y0,x1,y1,word,*_ in words:
                require(x0 >= left*72/25.4-2 and x1 <= page.rect.width-right*72/25.4+2,
                        f"Horizontal overflow on page {i+1}: {word} at {x0:.1f}..{x1:.1f}")
            for link in page.get_links():
                target = link.get("nameddest")
                if target:
                    require(link.get("page", -1) + 1 == final_pages[target],
                            f"Incorrect PDF destination on page {i+1}: {target}")
            require(all(ch[1] != 0 for span in page.get_texttrace() for ch in span["chars"]),
                    f"Missing font glyph on page {i+1}")
            fonts.update(f[0] for f in page.get_fonts())
        require(all(pdf.extract_font(x)[3] for x in fonts), "Unembedded PDF font")
    report = dict(pages=len(doc.pages), bytes=path.stat().st_size, index_terms=len(hits),
                  totals=dict(sum((Counter({k:v for k,v in row.items() if isinstance(v,int)}) for row in inventory.values()),Counter())),
                  sources=inventory, destinations=final_pages)
    path.with_suffix(".json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf8")
    return path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--volume", type=int, required=True)
    parser.add_argument("--sample-only", action="store_true")
    args = parser.parse_args()
    m = json.loads(read(PUB / f"volume-{args.volume}.json"))
    epoch = subprocess.check_output(["git", "show", "-s", "--format=%ct", "HEAD"], cwd=ROOT, text=True).strip()
    os.environ.setdefault("SOURCE_DATE_EPOCH", epoch)
    build = ROOT / "build" / f"volume-{args.volume}"
    build.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(dir=build))
    log = logging.FileHandler(work / "render.log", encoding="utf8")
    logger = logging.getLogger("weasyprint")
    logger.addHandler(log)
    logger.setLevel(logging.WARNING)
    print("Build:", work, flush=True)
    for sample in ([True] if args.sample_only else [True, False]):
        path = paginate(m, work, sample)
        log.flush()
        require(not read(work / "render.log").strip(), f"Review renderer warnings: {work / 'render.log'}")
        print("Validated:", path.name, flush=True)
    if not args.sample_only:
        output = ROOT / m["output"]
        output.parent.mkdir(parents=True, exist_ok=True)
        path.replace(output)
        print("Published:", output)


if __name__ == "__main__":
    main()

