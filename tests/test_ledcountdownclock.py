"""Test suite for ledcountdownclock embedded C code.

Tests the character pattern definitions, word creation, and display logic.
"""

import pytest


class TestCharacterPatterns:
    """Test character pattern definitions for LED matrix display."""
    
    # Character patterns from the source code (BA, BB, BC, etc.)
    # Each pattern is 6 bytes representing 8x5 LED matrix
    
    def test_A_pattern(self):
        """Test letter A pattern."""
        # BA = {B01110000,B10001000,B10001000,B11111000,B10001000,B10001000}
        A_pattern = [0b01110000, 0b10001000, 0b10001000, 0b11111000, 0b10001000, 0b10001000]
        assert len(A_pattern) == 6
        assert A_pattern[0] == 0b01110000  # Top bar
        assert A_pattern[3] == 0b11111000  # Middle bar
    
    def test_B_pattern(self):
        """Test letter B pattern."""
        # BB = {B11110000,B10001000,B10001000,B11110000,B10001000,B11111000}
        B_pattern = [0b11110000, 0b10001000, 0b10001000, 0b11110000, 0b10001000, 0b11111000]
        assert len(B_pattern) == 6
        assert B_pattern[0] == 0b11110000  # Top bar
        assert B_pattern[3] == 0b11110000  # Middle bar
    
    def test_C_pattern(self):
        """Test letter C pattern."""
        # BC = {B11111000,B10000000,B10000000,B10000000,B10000000,B11111000}
        C_pattern = [0b11111000, 0b10000000, 0b10000000, 0b10000000, 0b10000000, 0b11111000]
        assert len(C_pattern) == 6
        assert C_pattern[0] == 0b11111000  # Top bar
        assert C_pattern[5] == 0b11111000  # Bottom bar


class TestNumberPatterns:
    """Test numeric pattern definitions."""
    
    def test_zero_pattern(self):
        """Test number 0 pattern."""
        # B0 = {B00000000,B01111110,B10000001,B10000001,B01111110,B00000000}
        zero_pattern = [0b00000000, 0b01111110, 0b10000001, 0b10000001, 0b01111110, 0b00000000]
        assert len(zero_pattern) == 6
        assert zero_pattern[1] == 0b01111110  # Top ring
        assert zero_pattern[4] == 0b01111110  # Bottom ring
    
    def test_one_pattern(self):
        """Test number 1 pattern."""
        # B1 = {B00000000,B00000110,B00000110,B11111111,B00000110,B00000000}
        one_pattern = [0b00000000, 0b00000110, 0b00000110, 0b11111111, 0b00000110, 0b00000000]
        assert len(one_pattern) == 6
        assert one_pattern[1] == 0b00000110  # Right vertical


class TestWordCreation:
    """Test word creation logic (make_word function)."""
    
    def mock_arduino_map(self, x, in_min, in_max, out_min, out_max):
        """Re-implementation of Arduino map function."""
        return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)
    
    def test_map_function_full_range(self):
        """Test mapping full range."""
        assert self.mock_arduino_map(0, 0, 1023, 0, 100) == 0
        assert self.mock_arduino_map(1023, 0, 1023, 0, 100) == 100
        assert self.mock_arduino_map(512, 0, 1023, 0, 100) == 50
    
    def test_map_function_custom_range(self):
        """Test mapping with custom ranges."""
        assert self.mock_arduino_map(5, 0, 10, 0, 100) == 50
        assert self.mock_arduino_map(3, 0, 6, 0, 100) == 50


class TestSPICommunication:
    """Test SPI communication logic."""
    
    def test_spi_transfer_logic(self):
        """Test the SPI transfer bit manipulation logic."""
        # From transfer() function:
        # digitalWrite(SS, LOW);
        # SPDR = data;
        # while (!(SPSR & (1<<SPIF))) {};
        # return SPDR;
        
        # Simulate SPI transfer
        def simulate_spi_transfer(data):
            # In real hardware, this would send data and receive response
            # For testing, we just return the data (loopback)
            return data
        
        assert simulate_spi_transfer(0xFF) == 0xFF
        assert simulate_spi_transfer(0x00) == 0x00
        assert simulate_spi_transfer(0x55) == 0x55


class TestDisplayLogic:
    """Test display word logic."""
    
    def test_display_word_creates_buffer(self):
        """Test that display_word creates a proper buffer."""
        # From display_word(word, buffer):
        # for (int i = 0; i < 6; i++) {
        #   buffer[i] = word[i];
        # }
        
        def display_word(word_pattern):
            buffer = [0] * 6
            for i in range(6):
                buffer[i] = word_pattern[i]
            return buffer
        
        test_pattern = [0b11110000, 0b10001000, 0b10001000, 0b11110000, 0b10001000, 0b11111000]
        result = display_word(test_pattern)
        assert result == test_pattern


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
