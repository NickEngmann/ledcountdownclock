// Character mapping improvements for LED countdown clock
// This file provides a cleaner, more maintainable character mapping system

#ifndef CHAR_MAP_H
#define CHAR_MAP_H

// ASCII code constants for better readability
#define ASCII_UPPER_A 65
#define ASCII_UPPER_Z 90
#define ASCII_LOWER_A 97
#define ASCII_LOWER_Z 122
#define ASCII_SPACE 32
#define ASCII_EXCLAMATION 33
#define ASCII_QUOTE 34
#define ASCII_HASH 35
#define ASCII_DOLLAR 36
#define ASCII_PERCENT 37
#define ASCII_AMPERSAND 38
#define ASCII_APOSTROPHE 39
#define ASCII_PAREN_OPEN 40
#define ASCII_PAREN_CLOSE 41
#define ASCII_ASTERISK 42
#define ASCII_PLUS 43
#define ASCII_COMMA 44
#define ASCII_DASH 45
#define ASCII_PERIOD 46
#define ASCII_SLASH 47
#define ASCII_0 48
#define ASCII_9 57
#define ASCII_COLON 58
#define ASCII_SEMICOLON 59
#define ASCII_LESS 60
#define ASCII_EQUAL 61
#define ASCII_GREATER 62
#define ASCII_QUESTION 63
#define ASCII_AT 64

// Character lookup table - maps ASCII codes to pattern indices
// Index = ASCII code, Value = pattern index in dummy_array
const int8_t char_to_pattern[128] = {
  -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1,  // 0-15
  -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1,  // 16-31
  -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1,  // 32-47 (SPACE at 32)
  -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1,  // 48-63 (0-9 at 48-57, ? at 63)
  -1,  0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14,  // 64-79 (A-Z at 65-90)
  15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, -1, -1, -1, -1, -1,  // 80-95
  -1, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40,  // 96-111 (a-z at 97-122)
  41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, -1, -1, -1, -1, -1   // 112-127
};

// Helper function to get pattern index for a character
// Returns -1 if character is not supported
int8_t get_pattern_index(char c) {
    if (c < 0 || c >= 128) {
        return -1;  // Out of range
    }
    return char_to_pattern[(uint8_t)c];
}

// Helper function to map ASCII to pattern with fallback
void map_char_to_pattern(char c, byte* pattern) {
    int8_t idx = get_pattern_index(c);
    if (idx >= 0 && idx < 52) {  // Ensure valid index
        for (int i = 0; i < 6; i++) {
            pattern[i] = dummy_array[idx][i];
        }
    } else {
        // Fallback to SPACE pattern
        for (int i = 0; i < 6; i++) {
            pattern[i] = dummy_array[26][i];  // SPACE
        }
    }
}

#endif // CHAR_MAP_H
