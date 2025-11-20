#include <Adafruit_DotStar.h>
#define NUMPIXELS 20      // total number of LEDs in the LuMini ring RHS-LHS anticlockwise
#define DATAPIN   11
#define CLOCKPIN  13

Adafruit_DotStar strip(NUMPIXELS, DATAPIN, CLOCKPIN, DOTSTAR_BRG);
  
// ---- Colour Controls ----
//this is a GRBW LED strip, and the order is important
  int Green = 0;    // 0–255
  int Red   = 0;    // 0–255
  int Blue  = 0;    // 0–255
  int White = 0;    // 0–255 (master intensity) (White is both a colour and a brightness control)
  // ------------------------

void setup() {
  Serial.begin(115200);
  while (!Serial) {} // wait for serial port to connect. Needed for native USB
  strip.begin();
  strip.show();  // Initialize all pixels to 'off'

  Serial.println("READY");
}

// ---- Function: set all LEDs to white at a given intensity ----
void setWhite(uint8_t intensity) {
  for (uint16_t i = 0; i < strip.numPixels(); i++) {
    strip.setPixelColor(i, intensity, intensity, intensity); // G, R, B all equal = white
  }
  strip.show();
}
// --------------------------------------------------------------
void handleSerialCommands() {
  if (!Serial.available()) return;

  String cmd = Serial.readStringUntil('\n');
  cmd.trim();

  // SET_GRB g r b w
  if (cmd.startsWith("SET_GRBW")) {
    int g, r, b, w;
    // Validate and parse command
    if (sscanf(cmd.c_str(), "SET_GRBW %d %d %d %d", &g, &r, &b, &w) == 4) {
      // All parameters parsed successfully
   
       Green = constrain(g, 0, 255);
       Red   = constrain(r, 0, 255);
       Blue  = constrain(b, 0, 255);
       White = constrain(w, 0, 255);

       Serial.println("OK GRBW_SET");
  
    } else {
      Serial.println("ERROR INVALID_PARAMS");
    }
  }
  // SET_WHITE w
  else if (cmd.startsWith("SET_WHITE")) {
    int w;
    
    if (sscanf(cmd.c_str(), "SET_WHITE %d", &w) == 1) {
       White = constrain(w, 0, 255);
       Green = Red = Blue = 0;
       Serial.println("OK WHITE_SET");
    } else {
        Serial.println("ERROR INVALID_PARAMS");
    }
  }

  // Simple ping
  else if (cmd == "PING") {
    Serial.println("PONG");
  }
}

void loop() {

  // ---- NEW: listen for incoming serial commands ----

  handleSerialCommands();

  // ---------------------------------------------------

  // If White > 0 and colours are all zero, show pure white
  if (Green == 0 && Red == 0 && Blue == 0 && White > 0) {
    setWhite(White);
  } else {
    // Apply White as global brightness factor to colour mix
    int g = (Green * White) / 255;
    int r = (Red   * White) / 255;
    int b = (Blue  * White) / 255;

    for (uint16_t i = 0; i < strip.numPixels(); i++) {
      strip.setPixelColor(i, g, r, b);
    }
    strip.show();
  }

  delay(50);
}
