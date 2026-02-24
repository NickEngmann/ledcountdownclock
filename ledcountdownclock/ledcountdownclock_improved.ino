// LED Countdown Clock - Improved Version
// Character pattern definitions for 6x8 LED matrix display
// Format: {row1, row2, row3, row4, row5, row6}

// Uppercase letters (A-Z) - indices 0-25
#define BA {B01110000,B10001000,B10001000,B11111000,B10001000,B10001000}
#define BB {B11110000,B10001000,B10001000,B11110000,B10001000,B11111000}
#define BC {B11111000,B10000000,B10000000,B10000000,B10000000,B11111000}
#define BD {B11110000,B10001000,B10001000,B10001000,B10001000,B11110000}
#define BE {B11111000,B10000000,B10000000,B11110000,B10000000,B11111000}
#define BF {B11111000,B10000000,B10000000,B11110000,B10000000,B10000000}
#define BG {B01110000,B10001000,B10000000,B10011000,B10001000,B01110000}
#define BH {B10001000,B10001000,B11111000,B10001000,B10001000,B10001000}
#define BI {B11111000,B00100000,B00100000,B00100000,B00100000,B11111000}
#define BJ {B00111000,B00010000,B00010000,B00010000,B10010000,B01100000}
#define BK {B10001000,B10010000,B11100000,B11100000,B10010000,B10001000}
#define BL {B10000000,B10000000,B10000000,B10000000,B10000000,B11111000}
#define BM {B10001000,B11011000,B10101000,B10101000,B10001000,B10001000}
#define BN {B10001000,B11001000,B10101000,B10101000,B10011000,B10001000}
#define BO {B01110000,B10001000,B10001000,B10001000,B10001000,B01110000}
#define BP {B11110000,B10001000,B10001000,B11110000,B10000000,B10000000}
#define BQ {B01110000,B10001000,B10101000,B10011000,B01111000,B00001000}
#define BR {B11110000,B10001000,B10001000,B11110000,B10001000,B10001000}
#define BS {B01110000,B10001000,B01100000,B00010000,B10001000,B01110000}
#define BT {B11111000,B00100000,B00100000,B00100000,B00100000,B00100000}
#define BU {B10001000,B10001000,B10001000,B10001000,B10001000,B01110000}
#define BV {B10001000,B10001000,B10001000,B10001000,B01010000,B00100000}
#define BW {B10001000,B10001000,B10101000,B10101000,B10101000,B01010000}
#define BX {B10001000,B01010000,B00100000,B00100000,B01010000,B10001000}
#define BY {B10001000,B01010000,B00100000,B00100000,B00100000,B00100000}
#define BZ {B11111000,B00001000,B00110000,B01100000,B10000000,B11111000}

// Lowercase letters (a-z) - indices 26-51
#define LA {B00000000,B01110000,B00001000,B01111000,B10001000,B01111000}
#define LB {B10000000,B10000000,B10110000,B11001000,B10001000,B11110000}
#define LC {B00000000,B01110000,B10000000,B10000000,B10001000,B01110000}
#define LD {B00001000,B00001000,B01111000,B10001000,B10001000,B01111000}
#define LE {B00000000,B01110000,B10001000,B11111000,B10000000,B01110000}
#define LF {B00110000,B01001000,B01000000,B11100000,B01000000,B01000000}
#define LG {B00000000,B01111000,B10001000,B01111000,B00001000,B01110000}
#define LH {B10000000,B10000000,B10110000,B11001000,B10001000,B10001000}
#define LI {B00100000,B00000000,B01100000,B00100000,B00100000,B01111000}
#define LJ {B00010000,B00000000,B00111000,B00010000,B10010000,B01100000}
#define LK {B10000000,B10010000,B10100000,B11000000,B10100000,B10010000}
#define LL {B01100000,B00100000,B00100000,B00100000,B00100000,B01111000}
#define LM {B00000000,B00000000,B11010000,B10101000,B10101000,B10001000}
#define LN {B00000000,B00000000,B10110000,B11001000,B10001000,B10001000}
#define LO {B00000000,B01110000,B10001000,B10001000,B10001000,B01110000}
#define LP {B00000000,B11110000,B10001000,B11110000,B10000000,B10000000}
#define LQ {B00000000,B01101000,B10011000,B01111000,B00001000,B00001000}
#define LR {B00000000,B00000000,B10110000,B11001000,B10000000,B10000000}
#define LS {B00000000,B01110000,B10000000,B01110000,B00001000,B11110000}
#define LT {B01000000,B01000000,B11100000,B01000000,B01001000,B00110000}
#define LU {B00000000,B00000000,B10001000,B10001000,B10011000,B01101000}
#define LV {B00000000,B00000000,B10001000,B10001000,B01010000,B00100000}
#define LW {B00000000,B00000000,B10001000,B10101000,B10101000,B01010000}
#define LX {B00000000,B10001000,B01010000,B00100000,B01010000,B10001000}
#define LY {B00000000,B10001000,B10001000,B01111000,B00001000,B01110000}
#define LZ {B00000000,B11111000,B00010000,B00100000,B01000000,B11111000}

// Punctuation and symbols
#define SPACE {B00000000,B00000000,B00000000,B00000000,B00000000,B00000000}
#define DOT {B00000000,B00000000,B00000000,B00000000,B01100000,B01100000}
#define COMA {B00000000,B00000000,B00000000,B01110000,B01110000,B01100000}
#define LINE {B00000000,B00000000,B11111000,B11111000,B00000000,B00000000}
#define DEVIDE {B00001000,B00010000,B00100000,B00100000,B01000000,B10000000}
#define TWODOTS {B01100000,B01100000,B00000000,B00000000,B01100000,B01100000}
#define QUASTION {B01110000,B10001000,B00010000,B00100000,B00000000,B00100000}
#define MARK {B00100000,B01110000,B01110000,B00100000,B00000000,B00100000}

// Numbers (0-9)
#define NUM0 {B01110000,B10011000,B10101000,B10101000,B11001000,B01110000}
#define NUM1 {B00100000,B01100000,B10100000,B00100000,B00100000,B01110000}
#define NUM2 {B01110000,B10001000,B00001000,B01110000,B10000000,B11111000}
#define NUM3 {B11110000,B00001000,B00001000,B01111000,B00001000,B11110000}
#define NUM4 {B10001000,B10001000,B10001000,B11111000,B00001000,B00001000}
#define NUM5 {B11111000,B10000000,B11110000,B00001000,B10001000,B01110000}
#define NUM6 {B11111000,B10000000,B11111000,B10001000,B10001000,B11111000}
#define NUM7 {B11111000,B00001000,B00001000,B01111000,B00001000,B00001000}
#define NUM8 {B11111000,B10001000,B11111000,B10001000,B10001000,B11111000}
#define NUM9 {B11111000,B10001000,B11111000,B00001000,B00001000,B11111000}

// Character pattern array - organized by ASCII value
// Uppercase letters: ASCII 65-90 -> index 0-25
// Lowercase letters: ASCII 97-122 -> index 26-51
// Numbers: ASCII 48-57 -> index 52-61
// Punctuation: specific mappings

const byte patterns_6x8[70][6] = {
  // Uppercase A-Z (0-25)
  BA, BB, BC, BD, BE, BF, BG, BH, BI, BJ, BK, BL, BM, BN, BO, BP, BQ, BR, BS, BT, BU, BV, BW, BX, BY, BZ,
  // Lowercase a-z (26-51)
  LA, LB, LC, LD, LE, LF, LG, LH, LI, LJ, LK, LL, LM, LN, LO, LP, LQ, LR, LS, LT, LU, LV, LW, LX, LY, LZ,
  // Numbers 0-9 (52-61)
  NUM0, NUM1, NUM2, NUM3, NUM4, NUM5, NUM6, NUM7, NUM8, NUM9,
  // Punctuation (62-69)
  SPACE, DOT, COMA, LINE, DEVIDE, TWODOTS, QUASTION, MARK
};

// Helper function to get character pattern with bounds checking
// Returns 1 if valid pattern found, 0 otherwise
int get_char_pattern(char c, byte* out_pattern) {
  int ascii = (int)c;
  
  if (ascii >= 65 && ascii <= 90) {
    // Uppercase A-Z
    for (int i = 0; i < 6; i++) {
      out_pattern[i] = patterns_6x8[ascii - 65][i];
    }
    return 1;
  } else if (ascii >= 97 && ascii <= 122) {
    // Lowercase a-z
    for (int i = 0; i < 6; i++) {
      out_pattern[i] = patterns_6x8[ascii - 71][i];
    }
    return 1;
  } else if (ascii >= 48 && ascii <= 57) {
    // Numbers 0-9
    for (int i = 0; i < 6; i++) {
      out_pattern[i] = patterns_6x8[ascii - 20][i];
    }
    return 1;
  } else {
    // Check punctuation
    switch(ascii) {
      case 32: // space
        for (int i = 0; i < 6; i++) out_pattern[i] = patterns_6x8[62][i];
        return 1;
      case 33: // ! (mark)
        for (int i = 0; i < 6; i++) out_pattern[i] = patterns_6x8[67][i];
        return 1;
      case 44: // , (comma)
        for (int i = 0; i < 6; i++) out_pattern[i] = patterns_6x8[63][i];
        return 1;
      case 45: // - (line)
        for (int i = 0; i < 6; i++) out_pattern[i] = patterns_6x8[64][i];
        return 1;
      case 46: // . (dot)
        for (int i = 0; i < 6; i++) out_pattern[i] = patterns_6x8[61][i];
        return 1;
      case 47: // / (divide)
        for (int i = 0; i < 6; i++) out_pattern[i] = patterns_6x8[65][i];
        return 1;
      case 58: // : (two dots)
        for (int i = 0; i < 6; i++) out_pattern[i] = patterns_6x8[66][i];
        return 1;
      case 63: // ? (question)
        for (int i = 0; i < 6; i++) out_pattern[i] = patterns_6x8[68][i];
        return 1;
      default:
        // Space for unknown characters
        for (int i = 0; i < 6; i++) out_pattern[i] = patterns_6x8[62][i];
        return 0;
    }
  }
}

// Pin definitions
int latchPin = 10;
int clockPin = 13;
int dataPin = 11;
int clock = 9;
int Reset = 8;
int latchPinPORTB = latchPin - 8;
int clockPinPORTB = clockPin - 8;
int dataPinPORTB = dataPin - 8;

// Global variables
int i = 0;
int incomingByte[44];
long scrolling_word[6];
int array_turn = 0;
byte patterns[100][6];

// Function prototypes
void display_word(int loops, byte word_print[][6], int num_patterns, int delay_length);
void latchOn();
void latchOff();
void setupSPI();
byte spi_transfer(byte data);
byte make_word(long position, byte turn);

void setup() {
  Serial.begin(9600);
  pinMode(dataPin, OUTPUT);
  pinMode(clockPin, OUTPUT);
  pinMode(latchPin, OUTPUT);
  pinMode(clock, OUTPUT);
  pinMode(Reset, OUTPUT);
  digitalWrite(Reset, HIGH);
  digitalWrite(Reset, LOW);
  setupSPI();
}

void loop() {
  // Read serial data
  if (Serial.available() > 0) {
    delay(100);
    incomingByte[array_turn] = Serial.read();
    array_turn++;
    
    // Prevent buffer overflow
    if (array_turn >= 44) {
      array_turn = 0;
    }
  } else if (array_turn != 0) {
    // Process received characters
    for (int az = 0; az < array_turn; az++) {
      byte char_pattern[6];
      
      // Use helper function to get character pattern
      if (!get_char_pattern((char)incomingByte[az], char_pattern)) {
        // Unknown character, use space
        for (int lal = 0; lal < 6; lal++) {
          patterns[az][lal] = patterns_6x8[62][lal]; // SPACE
        }
      } else {
        // Copy the pattern
        for (int lal = 0; lal < 6; lal++) {
          patterns[az][lal] = char_pattern[lal];
        }
      }
    }
    
    // Display the word
    display_word(1, patterns, array_turn, 15);
    array_turn = 0;
  }
}

void latchOn() {
  bitSet(PORTB, latchPinPORTB);
}

void latchOff() {
  bitClear(PORTB, latchPinPORTB);
}

void setupSPI() {
  byte clr;
  SPCR |= ((1<<SPE) | (1<<MSTR)); // enable SPI as master
  SPCR &= ~((1<<SPR1) | (1<<SPR0)); // clear prescaler bits
  clr = SPSR; // clear SPI status reg
  clr = SPDR; // clear SPI data reg
