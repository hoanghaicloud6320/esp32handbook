#include <Arduino.h>
#include <WiFi.h>
#include <lwip/sockets.h>
#include <unistd.h>
#include <fcntl.h>
#include <cerrno>
#include "lab_config.h"

struct Peer {
  int fd = -1;
  uint8_t bytes[256];
  size_t sent = 0;
  size_t used = 0;
  uint32_t lastProgress = 0;
};

static Peer peers[3];
static int listener = -1;

// Hooks của ứng dụng, chạy trên loop task.
static void onConnect(int fd) { Serial.printf("connected fd=%d\n", fd); }
static void onData(Peer &p, size_t count) { p.sent = 0; p.used = count; }
static void onError(int fd, int error) { Serial.printf("fd=%d error=%d\n", fd, error); }
static void onDisconnect(Peer &p) {
  Serial.printf("closed fd=%d\n", p.fd);
  close(p.fd);
  p.fd = -1;
  p.sent = p.used = 0;
}
static bool temporary(int error) {
  return error == EAGAIN || error == EWOULDBLOCK || error == EINTR;
}
static bool makeSelectable(int fd) {
  if (fd < 0 || fd >= FD_SETSIZE) return false;
  int flags = fcntl(fd, F_GETFL, 0);
  return flags >= 0 && fcntl(fd, F_SETFL, flags | O_NONBLOCK) == 0;
}

void setup() {
  Serial.begin(115200);
  if (!WiFi.softAP("ESP32-Handbook", LAB_AP_PASSWORD)) {
    Serial.println("AP init failed"); return;
  }
  sockaddr_in addr{};
  addr.sin_family = AF_INET;
  addr.sin_addr.s_addr = htonl(INADDR_ANY);
  addr.sin_port = htons(4242);
  int fd = socket(AF_INET, SOCK_STREAM, IPPROTO_TCP);
  if (fd < 0 || !makeSelectable(fd) ||
      bind(fd, reinterpret_cast<sockaddr*>(&addr), sizeof addr) < 0 || listen(fd, 3) < 0) {
    onError(fd, errno);
    if (fd >= 0) close(fd);
    WiFi.softAPdisconnect(true);
    return;
  }
  listener = fd;
  Serial.print("TCP 4242 @ "); Serial.println(WiFi.softAPIP());
}

static void acceptOne() {
  int client = accept(listener, nullptr, nullptr);
  if (client < 0) {
    int error = errno;
    if (!temporary(error)) onError(listener, error);
    return;
  }
  if (makeSelectable(client)) {
    for (Peer &p : peers) {
      if (p.fd == -1) {
        p.fd = client;
        p.lastProgress = millis();
        onConnect(client);
        return;
      }
    }
  }
  close(client);
}

void loop() {
  if (listener < 0) { delay(250); return; }
  fd_set readers, writers;
  FD_ZERO(&readers); FD_ZERO(&writers);
  FD_SET(listener, &readers);
  int highest = listener;
  for (Peer &p : peers) {
    if (p.fd < 0) continue;
    if (uint32_t(millis() - p.lastProgress) >= 30000) {
      onDisconnect(p); continue;
    }
    if (p.used > p.sent) FD_SET(p.fd, &writers);
    else FD_SET(p.fd, &readers);
    if (p.fd > highest) highest = p.fd;
  }
  timeval wait{0, 200000};
  int result = select(highest + 1, &readers, &writers, nullptr, &wait);
  if (result < 0) {
    int error = errno;
    if (error != EINTR) {
      onError(listener, error);
      for (Peer &p : peers) if (p.fd >= 0) onDisconnect(p);
      close(listener); listener = -1;
      WiFi.softAPdisconnect(true);
    }
    return;
  }
  if (result == 0) return;
  // Xử lý peer cũ trước khi nhận fd mới để tránh tái dùng bit readiness cũ.
  for (Peer &p : peers) {
    if (p.fd < 0) continue;
    ssize_t n;
    if (FD_ISSET(p.fd, &writers)) {
      n = send(p.fd, p.bytes + p.sent, p.used - p.sent, 0);
      if (n > 0) p.sent += static_cast<size_t>(n);
    } else if (FD_ISSET(p.fd, &readers)) {
      n = recv(p.fd, p.bytes, sizeof p.bytes, 0);
      if (n > 0) onData(p, static_cast<size_t>(n));
    } else continue;
    if (n > 0) p.lastProgress = millis();
    else if (n == 0) onDisconnect(p);
    else {
      int error = errno;
      if (!temporary(error)) { onError(p.fd, error); onDisconnect(p); }
    }
  }
  if (FD_ISSET(listener, &readers)) acceptOne();
}
