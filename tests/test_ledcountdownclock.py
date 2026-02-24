"""Test suite for ledcountdownclock Arduino project.

Tests re-implemented algorithms from the .ino file:
- Character pattern generation
- Scrolling logic
- Value mapping
- SPI communication simulation
"""

import pytest

# Character patterns from the .ino file
def get_char_pattern(char):
    """Get the LED pattern for a character."""
    patterns = {
        'A': [0x70, 0x88, 0x88, 0xF8, 0x88, 0x88],
        'B': [0xF8, 0x88, 0x88, 0xF8, 0x88, 0xF8],
        'C': [0x7C, 0x40, 0x40, 0x40, 0x40, 0x7C],
        'D': [0xF8, 0x88, 0x88, 0x88, 0x88, 0xF8],
        'E': [0xFC, 0x44, 0x44, 0x7C, 0x40, 0xFC],
        'F': [0xFC, 0x44, 0x44, 0x7C, 0x40, 0x40],
        'G': [0x7C, 0x40, 0x40, 0x5C, 0x40, 0x7C],
        'H': [0xF8, 0x10, 0x10, 0x10, 0x10, 0xF8],
        'I': [0x7C, 0x10, 0x10, 0x10, 0x10, 0x7C],
        'J': [0x78, 0x10, 0x10, 0x10, 0x20, 0x7C],
        'K': [0xF8, 0x20, 0x40, 0x40, 0x20, 0xF8],
        'L': [0xF8, 0x10, 0x10, 0x10, 0x10, 0x10],
        'M': [0xF8, 0x30, 0x50, 0x90, 0x30, 0xF8],
        'N': [0xF8, 0x30, 0x50, 0x90, 0x10, 0xF8],
        'O': [0x7C, 0x88, 0x88, 0x88, 0x88, 0x7C],
        'P': [0xF8, 0x88, 0x88, 0xF8, 0x40, 0x40],
        'Q': [0x7C, 0x88, 0x88, 0x98, 0xA8, 0x7C],
        'R': [0xF8, 0x88, 0x88, 0xF8, 0x20, 0x40],
        'S': [0x7C, 0x40, 0x40, 0x7C, 0x40, 0x7C],
        'T': [0x7C, 0x10, 0x10, 0x10, 0x10, 0x10],
        'U': [0xF8, 0x10, 0x10, 0x10, 0x10, 0xF8],
        'V': [0xF0, 0x20, 0x20, 0x20, 0x20, 0xF0],
        'W': [0xF8, 0x10, 0x50, 0x50, 0x10, 0xF8],
        'X': [0xF8, 0x20, 0x40, 0x40, 0x20, 0xF8],
        'Y': [0x7C, 0x10, 0x10, 0x10, 0x20, 0x40],
        'Z': [0x7C, 0x10, 0x20, 0x40, 0x80, 0x7C],
        '0': [0x7C, 0x88, 0x88, 0x88, 0x88, 0x7C],
        '1': [0x10, 0x30, 0x50, 0x10, 0x10, 0x10],
        '2': [0x7C, 0x08, 0x08, 0x7C, 0x80, 0x7C],
        '3': [0x7C, 0x08, 0x08, 0x7C, 0x08, 0x7C],
        '4': [0x08, 0x18, 0x28, 0x48, 0xF8, 0x08],
        '5': [0xFC, 0x40, 0x40, 0x7C, 0x08, 0x7C],
        '6': [0x7C, 0x40, 0x40, 0x7C, 0x40, 0x7C],
        '7': [0xFC, 0x08, 0x10, 0x20, 0x40, 0x40],
        '8': [0x7C, 0x40, 0x40, 0x7C, 0x40, 0x7C],
        '9': [0x7C, 0x40, 0x40, 0x7C, 0x08, 0x7C],
        ' ': [0x00, 0x00, 0x00, 0x00, 0x00, 0x00],
    }
    return patterns.get(char.upper(), patterns[' '])


def test_char_pattern_a():
    """Test character 'A' pattern."""
    pattern = get_char_pattern('A')
    assert len(pattern) == 6
    assert pattern == [0x70, 0x88, 0x88, 0xF8, 0x88, 0x88]


def test_char_pattern_zero():
    """Test character '0' pattern."""
    pattern = get_char_pattern('0')
    assert len(pattern) == 6
    assert pattern == [0x7C, 0x88, 0x88, 0x88, 0x88, 0x7C]


def test_char_pattern_space():
    """Test space character pattern."""
    pattern = get_char_pattern(' ')
    assert len(pattern) == 6
    assert pattern == [0x00, 0x00, 0x00, 0x00, 0x00, 0x00]


def test_char_pattern_case_insensitive():
    """Test that pattern lookup is case insensitive."""
    assert get_char_pattern('a') == get_char_pattern('A')
    assert get_char_pattern('z') == get_char_pattern('Z')


def test_char_pattern_unknown():
    """Test unknown character defaults to space."""
    pattern = get_char_pattern('@')
    assert pattern == [0x00, 0x00, 0x00, 0x00, 0x00, 0x00]


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino map() function."""
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


def test_arduino_map_basic():
    """Test basic map function."""
    assert arduino_map(512, 0, 1023, 0, 100) == 50


def test_arduino_map_edge_min():
    """Test map function at minimum input."""
    assert arduino_map(0, 0, 1023, 0, 100) == 0


def test_arduino_map_edge_max():
    """Test map function at maximum input."""
    assert arduino_map(1023, 0, 1023, 0, 100) == 100


def test_arduino_map_range_conversion():
    """Test map function with different ranges."""
    assert arduino_map(256, 0, 1023, 0, 255) == 63


def test_arduino_map_negative_range():
    """Test map function with negative output range."""
    assert arduino_map(512, 0, 1023, -100, 100) == 0


class ScrollingDisplay:
    """Simulates the scrolling display logic from the .ino file."""
    
    def __init__(self, width=6):
        self.width = width
        self.buffer = []
        self.current_pos = 0
    
    def add_text(self, text):
        """Add text to the display buffer."""
        self.buffer = []
        for char in text:
            pattern = get_char_pattern(char)
            self.buffer.extend(pattern)
    
    def scroll(self):
        """Scroll the display by one position."""
        if len(self.buffer) > self.width:
            self.buffer.pop(0)
            self.buffer.append(0x00)
    
    def get_display(self):
        """Get current display content."""
        return self.buffer[:self.width]


def test_scrolling_display_add_text():
    """Test adding text to scrolling display."""
    display = ScrollingDisplay()
    display.add_text("A")
    assert len(display.buffer) == 6


def test_scrolling_display_scroll():
    """Test scrolling functionality."""
    display = ScrollingDisplay()
    display.add_text("AB")
    initial_buffer = list(display.buffer)
    display.scroll()
    # After scroll, first byte should be removed and 0x00 added
    assert len(display.buffer) == len(initial_buffer)


def test_scrolling_display_get_display():
    """Test getting current display content."""
    display = ScrollingDisplay()
    display.add_text("A")
    display_content = display.get_display()
    assert len(display_content) == 6


def test_scrolling_display_multiple_chars():
    """Test scrolling display with multiple characters."""
    display = ScrollingDisplay()
    display.add_text("ABC")
    # A(6) + B(6) + C(6) = 18 bytes
    assert len(display.buffer) == 18


def test_scroll_empty_buffer():
    """Test scrolling an empty buffer."""
    display = ScrollingDisplay()
    display.scroll()  # Should not crash
    assert len(display.buffer) == 0


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
