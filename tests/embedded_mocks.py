"""embedded_mocks.py — Mock implementations for Arduino/embedded C functions.

This module provides Python implementations of Arduino functions that are
used in the main .ino file, allowing them to be tested in Python.
"""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Map a value from one range to another.
    
    Arduino equivalent: map(x, in_min, in_max, out_min, out_max)
    """
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Constrain a value to be within a range.
    
    Arduino equivalent: constrain(x, a, b)
    """
    if x < a:
        return a
    elif x > b:
        return b
    return x


class MockUART:
    """Mock UART serial communication for testing."""
    
    def __init__(self):
        self.buffer = []
        self.baud_rate = 9600
        self.available_count = 0
    
    def begin(self, baud_rate):
        """Initialize UART with specified baud rate."""
        self.baud_rate = baud_rate
    
    def write(self, data):
        """Write data to the buffer."""
        if isinstance(data, int):
            self.buffer.append(data)
        elif isinstance(data, str):
            for char in data:
                self.buffer.append(ord(char))
    
    def read(self):
        """Read and remove the first byte from the buffer."""
        if self.buffer:
            return self.buffer.pop(0)
        return -1
    
    def available(self):
        """Return the number of bytes available for reading."""
        return len(self.buffer)
    
    def reset(self):
        """Clear the buffer."""
        self.buffer = []


class ArduinoConstants:
    """Arduino-like constants for testing."""
    
    HIGH = 1
    LOW = 0
    INPUT = 0
    OUTPUT = 1
    
    # Common pin definitions
    LED_BUILTIN = 13
    
    # SPI constants
    SPI_MODE0 = 0
    SPI_MODE1 = 1
    SPI_MODE2 = 2
    SPI_MODE3 = 3


# Create a singleton instance for testing
_uart = None
_arduino_consts = None


def get_uart():
    """Get or create the UART mock instance."""
    global _uart
    if _uart is None:
        _uart = MockUART()
    return _uart


def get_arduino_consts():
    """Get or create the Arduino constants instance."""
    global _arduino_consts
    if _arduino_consts is None:
        _arduino_consts = ArduinoConstants()
    return _arduino_consts
