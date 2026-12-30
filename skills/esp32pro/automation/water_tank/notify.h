// Wi-Fi, clock and Telegram messages for the automation recipes.
// Copy of automation/notify.h: keep every copy identical (the tests check it).
#pragma once
#include <WiFi.h>
#include <HTTPClient.h>
#include <NetworkClientSecure.h>
#include <time.h>
#include "secrets.h"

const int QUEUE_MAX = 8;
String queueText[QUEUE_MAX];
int queueSize = 0;
unsigned long lastWifiTry = 0;
unsigned long lastSendTry = 0;

String urlEncode(const String &text) {
  const char *hex = "0123456789ABCDEF";
  String out;
  for (size_t i = 0; i < text.length(); i++) {
    uint8_t c = text[i];
    if (isalnum(c)) { out += (char)c; continue; }
    out += '%';
    out += hex[c >> 4];
    out += hex[c & 15];
  }
  return out;
}

String stamp() {
  time_t now = time(nullptr);
  if (now < 1700000000) return "[" + String(millis() / 1000) + " s after boot] ";
  char buf[24];
  strftime(buf, sizeof(buf), "[%d/%m %H:%M] ", localtime(&now));
  return String(buf);
}

// Keeps the message until it is delivered. The time is the time of the event.
void notify(const String &message) {
  String full = stamp() + message;
  Serial.println(full);
  if (queueSize == QUEUE_MAX) {  // full: drop the oldest
    for (int i = 1; i < QUEUE_MAX; i++) queueText[i - 1] = queueText[i];
    queueSize--;
  }
  queueText[queueSize++] = full;
}

bool sendTelegram(const String &text) {
  NetworkClientSecure client;
  client.useBuiltinCACertBundle();  // the server certificate is checked
  HTTPClient http;
  String url = "https://api.telegram.org/bot";
  url += TELEGRAM_TOKEN;
  url += "/sendMessage";
  if (!http.begin(client, url)) return false;
  http.addHeader("Content-Type", "application/x-www-form-urlencoded");
  int code = http.POST("chat_id=" + urlEncode(TELEGRAM_CHAT_ID) + "&text=" + urlEncode(text));
  http.end();
  Serial.printf("telegram http=%d\n", code);
  return code == 200;
}

void notifyBegin() {
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASS);
  configTzTime(TIME_ZONE, "pool.ntp.org");
}

// Call on every loop: reconnects and sends what is waiting.
void notifyLoop() {
  if (WiFi.status() != WL_CONNECTED) {
    if (millis() - lastWifiTry > 30000) {
      lastWifiTry = millis();
      WiFi.disconnect();
      WiFi.begin(WIFI_SSID, WIFI_PASS);
    }
    return;
  }
  if (queueSize == 0 || millis() - lastSendTry < 5000) return;
  lastSendTry = millis();
  if (!sendTelegram(queueText[0])) return;
  for (int i = 1; i < queueSize; i++) queueText[i - 1] = queueText[i];
  queueSize--;
}

// True or false only after the reading stays the same for holdMs.
struct Stable {
  bool value;
  bool last;
  unsigned long since;
  unsigned long holdMs;
  bool changed(bool reading) {
    if (reading != last) { last = reading; since = millis(); }
    if (reading == value || millis() - since < holdMs) return false;
    value = reading;
    return true;
  }
};
