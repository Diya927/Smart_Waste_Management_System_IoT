/*
 * Smart Waste Management System - High-Performance Responsive Firmware
 * Uses non-blocking timers for real-time local updates and timed cloud syncing.
 */

#include <WiFi.h>
#include <HTTPClient.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

// 📶 Network & Cloud Credentials
const char* WIFI_SSID = "Wokwi-GUEST"; 
const char* WIFI_PASSWORD = "";
const char* API_KEY = "PLACEHOLDER_THINGSPEAK_WRITE_API_KEY"; 

// 📍 Hardwired Pin Mapping
const int TRIG_PIN = 5;
const int ECHO_PIN = 18;
const int BUZZER_PIN = 12;
const int LED_PIN = 14;

// 📏 Calibration Configuration
const float BIN_HEIGHT_CM = 30.0;

// ⏱️ Non-Blocking Timer Variables
unsigned long lastCloudUpdateTime = 0;
const unsigned long CLOUD_INTERVAL = 15000; // Cloud upload sync every 15 seconds

LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() {
  Serial.begin(115200);
  
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(LED_PIN, OUTPUT);

  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("SYSTEM STARTING");

  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  lcd.clear();
  lcd.print("SYSTEM ONLINE");
  delay(1000);
}

void loop() {
  // === LOCAL UPDATE BLOCK (Runs instantly on every loop cycle) ===
  
  // 1. Calculate distance via ultrasonic wave bounce
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  long duration = pulseIn(ECHO_PIN, HIGH);
  float distance = (duration * 0.0343) / 2.0;
  if (distance > BIN_HEIGHT_CM) distance = BIN_HEIGHT_CM;

  // 2. Compute fill percentage level
  float fill_percentage = ((BIN_HEIGHT_CM - distance) / BIN_HEIGHT_CM) * 100.0;
  if (fill_percentage < 0) fill_percentage = 0.0;

  // 3. Process alert state machine logic instantly
  int status_code = 0; 
  String status_str = "EMPTY";

  if (fill_percentage >= 80.0) {
    status_code = 2;
    status_str = "FULL!!";
    digitalWrite(LED_PIN, HIGH);
    tone(BUZZER_PIN, 1000); 
  } 
  else if (fill_percentage >= 40.0) {
    status_code = 1;
    status_str = "HALF-FULL";
    digitalWrite(LED_PIN, LOW);
    noTone(BUZZER_PIN);
  } 
  else {
    status_code = 0;
    status_str = "EMPTY";
    digitalWrite(LED_PIN, LOW);
    noTone(BUZZER_PIN);
  }

  // 4. Update the visual LCD display screen instantly
  lcd.setCursor(0, 0);
  lcd.printf("Fill Level: %.1f%%  ", fill_percentage); // Spaces clear old numbers
  lcd.setCursor(0, 1);
  lcd.print("Status: " + status_str + "    ");

  // === CLOUD TELEMETRY BLOCK (Runs only once every 15 seconds) ===
  if (millis() - lastCloudUpdateTime >= CLOUD_INTERVAL) {
    if (WiFi.status() == WL_CONNECTED) {
      HTTPClient http;
      String url = "https://api.thingspeak.com/update?api_key=" + String(API_KEY) +
             "&field1=" + String(distance) +
             "&field2=" + String(fill_percentage) +
             "&field3=" + String(status_code);
      
      http.begin(url);
      int httpResponseCode = http.GET();
      if (httpResponseCode > 0) {
        Serial.println("🌐 Cloud Update Streamed Successfully.");
      }
      http.end();
    }
    lastCloudUpdateTime = millis(); // Reset cloud timer
  }

  delay(200); // Small delay just to keep the simulation smooth (0.2 seconds)
}