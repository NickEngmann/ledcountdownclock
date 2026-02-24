// ledcountdownclock.h - Header file for LED Countdown Clock
// This file contains function declarations and constants for the embedded C code

#ifndef LEDCOUNTDOWNCLOCK_H
#define LEDCOUNTDOWNCLOCK_H

#include <Arduino.h>

// SPI Pin Definitions
#define SPI_CLOCK_PIN 13
#define SPI_DATA_PIN 11
#define SPI_LATCH_PIN 8

// Display Constants
#define NUM_DIGITS 4
#define MAX_COUNTDOWN_TIME 9999

// Character definitions for 7-segment display
// Each character is represented as 6 bytes for the segments
extern const unsigned char char_A[6];
extern const unsigned char char_B[6];
extern const unsigned char char_C[6];
extern const unsigned char char_D[6];
extern const unsigned char char_E[6];
extern const unsigned char char_F[6];
extern const unsigned char char_0[6];
extern const unsigned char char_1[6];
extern const unsigned char char_2[6];
extern const unsigned char char_3[6];
extern const unsigned char char_4[6];
extern const unsigned char char_5[6];
extern const unsigned char char_6[6];
extern const unsigned char char_7[6];
extern const unsigned char char_8[6];
extern const unsigned char char_9[6];
extern const unsigned char char_H[6];
extern const unsigned char char_E[6];
extern const unsigned char char_L[6];
extern const unsigned char char_P[6];
extern const unsigned char char_O[6];
extern const unsigned char char_S[6];
extern const unsigned char char_U[6];
extern const unsigned char char_Y[6];
extern const unsigned char char_MINUS[6];
extern const unsigned char char_SPACE[6];

// Function declarations
void setup_spi(void);
void write_byte(unsigned char data);
void update_display(void);
void clear_display(void);
void set_digit(unsigned char position, unsigned char data);
void display_char(unsigned char position, const unsigned char* character);
void display_number(int number);
void display_string(const char* str);
void countdown_start(int seconds);
void countdown_update(void);
void setup(void);
void loop(void);

#endif // LEDCOUNTDOWNCLOCK_H
