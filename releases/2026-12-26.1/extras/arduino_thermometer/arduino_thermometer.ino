/* A thermometer that EPICS can read. Arduino UNO R4 WiFi + TMP36 sensor.
 *
 * It listens on TCP port 5025 and answers two questions, each ended by a line feed:
 *   *IDN?   ->  ARDUINO,TEMP,1,1.0
 *   TEMP?   ->  23.41            (degrees Celsius)
 * Wiring: TMP36 left pin to 5V, middle pin to A0, right pin to GND (flat side towards you).
 * To add a value: connect a sensor, then add one more "else if" below.
 */
#include <WiFiS3.h>

const char NETWORK[]  = "YOUR-WIFI-NAME";
const char PASSWORD[] = "YOUR-WIFI-PASSWORD";
const IPAddress ADDRESS(192, 168, 50, 61);      // a free address of the lab network

WiFiServer server(5025);
WiFiClient client;
String line;

void setup() {
  Serial.begin(115200);
  analogReadResolution(14);                     // 0..16383 for 0..5 V
  WiFi.config(ADDRESS);
}

float temperature() {
  long sum = 0;
  for (int i = 0; i < 50; i++) sum += analogRead(A0);
  float volts = sum / 50.0 / 16383.0 * 5.0;
  return (volts - 0.5) * 100.0;                 // TMP36: 0.5 V at 0 C, 10 mV per degree
}

void loop() {
  if (WiFi.status() != WL_CONNECTED) {          // also reconnects after a loss
    WiFi.begin(NETWORK, PASSWORD);
    delay(3000);
    server.begin();
    return;
  }
  if (!client || !client.connected()) {
    client = server.available();
    line = "";
    return;
  }
  while (client.available()) {
    char c = client.read();
    if (c == '\r') continue;
    if (c != '\n') { if (line.length() < 60) line += c; continue; }
    if (line == "*IDN?")      client.print("ARDUINO,TEMP,1,1.0\n");
    else if (line == "TEMP?") { client.print(temperature(), 2); client.print("\n"); }
    line = "";
  }
}
