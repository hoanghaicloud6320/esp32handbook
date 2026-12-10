#include <Arduino.h>
#include <WiFi.h>
#include <lwip/sockets.h>
#include <unistd.h>
#include <cerrno>
#include <cstring>
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"
#include "lab_config.h"
#if !defined(LAB_INPUT_PIN)
#error "Set LAB_INPUT_PIN in include/lab_config.h to a verified input pad."
#endif

struct Reading { uint32_t seq, ms; int level; };
static QueueHandle_t latest = nullptr;
static int endpoint = -1;

static void sample(void *) {
  TickType_t base = xTaskGetTickCount();
  uint32_t seq = 0;
  for (;;) {
    Reading r{++seq, uint32_t(millis()), digitalRead(LAB_INPUT_PIN)};
    xQueueOverwrite(latest, &r);
    xTaskDelayUntil(&base, pdMS_TO_TICKS(20));
  }
}

void setup() {
  Serial.begin(115200);
  latest = xQueueCreate(1, sizeof(Reading));
  if (!latest) { Serial.println("queue allocation failed"); return; }
  pinMode(LAB_INPUT_PIN, INPUT); // external pull-up to 3V3; button to GND
  if (!WiFi.softAP("ESP32-Handbook", LAB_AP_PASSWORD)) {
    Serial.println("AP failed"); vQueueDelete(latest); latest = nullptr; return;
  }
  sockaddr_in local{};
  local.sin_family = AF_INET;
  local.sin_addr.s_addr = htonl(INADDR_ANY);
  local.sin_port = htons(4243);
  timeval timeout{0, 200000};
  endpoint = socket(AF_INET, SOCK_DGRAM, IPPROTO_UDP);
  if (endpoint < 0 || bind(endpoint, reinterpret_cast<sockaddr*>(&local), sizeof local) < 0 ||
      setsockopt(endpoint, SOL_SOCKET, SO_RCVTIMEO, &timeout, sizeof timeout) < 0 ||
      setsockopt(endpoint, SOL_SOCKET, SO_SNDTIMEO, &timeout, sizeof timeout) < 0 ||
      xTaskCreate(sample, "sample", 3072, nullptr, 1, nullptr) != pdPASS) {
    Serial.println("UDP or sampler initialization failed");
    if (endpoint >= 0) close(endpoint);
    endpoint = -1;
    WiFi.softAPdisconnect(true);
    vQueueDelete(latest); latest = nullptr;
    return;
  }
  Serial.print("UDP 4243 @ "); Serial.println(WiFi.softAPIP());
}

void loop() {
  if (endpoint < 0) { delay(250); return; }
  char request[4];
  sockaddr_in peer{};
  socklen_t length = sizeof peer;
  ssize_t n = recvfrom(endpoint, request, sizeof request, 0, reinterpret_cast<sockaddr*>(&peer), &length);
  if (n < 0) {
    int error = errno;
    if (error != EWOULDBLOCK && error != EAGAIN && error != EINTR) {
      Serial.printf("recv errno=%d\n", error); delay(200);
    }
    return;
  }
  if (n != 3 || memcmp(request, "GET", 3) != 0) return;
  Reading r{};
  if (xQueuePeek(latest, &r, 0) != pdTRUE) return;
  char reply[80];
  int size = snprintf(reply, sizeof reply, "%lu %lu %d\n",
                      (unsigned long)r.seq, (unsigned long)r.ms, r.level);
  if (size > 0 && size < (int)sizeof reply &&
      sendto(endpoint, reply, size, 0, reinterpret_cast<sockaddr*>(&peer), length) != size) {
    Serial.printf("send errno=%d\n", errno);
  }
}
