#include <Arduino.h>
#include <WiFi.h>
#include <lwip/sockets.h>
#include <lwip/netdb.h>
#include <fcntl.h>
#include <unistd.h>
#include <cerrno>
#include <cstring>
#include "lab_config.h"
#if !defined(LAB_HOST) || !defined(LAB_SERVICE) || !defined(LAB_SSID) || !defined(LAB_PASSWORD)
#error "Set Wi-Fi credentials, hostname and port of a TCP echo server in lab_config.h."
#endif

// One owner for DNS list, socket and transfer buffers. Timeout uses wrap-safe subtraction.
static bool waitReady(int fd, bool writing, uint32_t start) {
  for (;;) {
    uint32_t age = millis() - start;
    if (age >= 4000) return false;
    uint32_t left = 4000 - age;
    timeval limit{long(left / 1000), long(left % 1000) * 1000};
    fd_set io;
    FD_ZERO(&io);
    FD_SET(fd, &io);
    int ready = select(fd + 1, writing ? nullptr : &io, writing ? &io : nullptr, nullptr, &limit);
    if (ready >= 0) return ready > 0;
    if (errno != EINTR) return false;
  }
}
static bool exchange(int fd, const addrinfo &address) {
  int flags = fcntl(fd, F_GETFL, 0);
  if (flags < 0 || fcntl(fd, F_SETFL, flags | O_NONBLOCK) < 0) return false;
  uint32_t start = millis();
  if (connect(fd, address.ai_addr, address.ai_addrlen) < 0) {
    if (errno != EINPROGRESS || !waitReady(fd, true, start)) return false;
    int reason = 0;
    socklen_t size = sizeof reason;
    if (getsockopt(fd, SOL_SOCKET, SO_ERROR, &reason, &size) < 0 || reason != 0) return false;
  }
  const char message[] = "sample\n";
  char reply[sizeof(message) - 1];
  for (int pass = 0; pass < 2; ++pass) {
    bool writing = pass == 0;
    size_t offset = 0;
    while (offset < sizeof reply) {
      if (!waitReady(fd, writing, start)) return false;
      size_t remaining = sizeof reply - offset;
      ssize_t n = writing ? send(fd, message + offset, remaining, 0)
                          : recv(fd, reply + offset, remaining, 0);
      if (n > 0) offset += size_t(n);
      else if (n == 0 || (errno != EINTR && errno != EAGAIN && errno != EWOULDBLOCK)) return false;
    }
  }
  return memcmp(reply, message, sizeof reply) == 0;
}
static bool query() {
  addrinfo hints{};
  hints.ai_family = AF_INET;
  hints.ai_socktype = SOCK_STREAM;
  addrinfo *addresses = nullptr;
  int error = getaddrinfo(LAB_HOST, LAB_SERVICE, &hints, &addresses);
  if (error != 0) { Serial.printf("DNS EAI=%d\n", error); return false; }
  bool ok = false;
  for (auto *p = addresses; p && !ok; p = p->ai_next) {
    int fd = socket(p->ai_family, p->ai_socktype, p->ai_protocol);
    if (fd < 0) continue;
    if (fd < FD_SETSIZE) ok = exchange(fd, *p);
    close(fd);
  }
  freeaddrinfo(addresses);
  return ok;
}
void setup() {
  Serial.begin(115200);
  WiFi.mode(WIFI_STA);
  WiFi.setAutoReconnect(true);
  WiFi.begin(LAB_SSID, LAB_PASSWORD);
}
void loop() {
  if (WiFi.status() == WL_CONNECTED) Serial.println(query() ? "echo matched" : "echo failed");
  delay(3000);
}
