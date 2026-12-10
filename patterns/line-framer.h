#pragma once
#include <cstddef>
#include <cstdint>

// LF framing, binary-safe except LF. Oversize line: discard through its LF.
// Callback receives a borrowed view; copy bytes if they must outlive the call.
struct LineFramer {
  uint8_t bytes[128]{};
  size_t length = 0;
  bool discarding = false;

  void feed(const uint8_t *data, size_t count,
            void (*onLine)(const uint8_t *, size_t)) {
    for (size_t i = 0; i < count; ++i) {
      uint8_t c = data[i];
      if (c == '\n') {
        if (!discarding) onLine(bytes, length);
        length = 0;
        discarding = false;
      } else if (!discarding) {
        if (length == sizeof bytes) discarding = true;
        else bytes[length++] = c;
      }
    }
  }
};
