#include <Arduino.h>
#include <BLE.h>
static const char *serviceId = "156ab222-83ba-4ac0-872b-a1b55da443b4";
static const char *valueId = "156ab223-83ba-4ac0-872b-a1b55da443b4";
static bool startService() {
  if (!BLE.begin("Handbook")) return false;
  auto server = BLE.createServer();
  if (!server) return false;
  server.onDisconnect([](BLEServer s, const BLEConnInfo &, uint8_t) { s.startAdvertising(); });
  auto service = server.createService(serviceId);
  if (!service) return false;
  auto value = service.createCharacteristic(valueId, BLEProperty::Read, BLEPermission::ReadWriteOpen);
  if (!value) return false;
  value.setValue("Volume I");
  if (!server.start()) return false;
  auto advertising = BLE.getAdvertising();
  advertising.addServiceUUID(serviceId);
  return bool(advertising.start());
}
void setup() {
  Serial.begin(115200);
  Serial.println(startService() ? "BLE ready" : "BLE init failed");
}
void loop() { delay(500); }
