"""Mock implementations for Arduino embedded C functions.

These mocks allow testing of Arduino algorithms in Python by re-implementing
the core functions that would normally be available in the Arduino environment.
"""


class ArduinoConstants:
    """Provides Arduino-like constants for testing."""
    HIGH = 1
    LOW = 0
    
    # Common pin constants
    LED_BUILTIN = 13
    
    # SPI constants
    SPI_MODE0 = 0
    SPI_MODE1 = 1
    SPI_MODE2 = 2
    SPI_MODE3 = 3


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function.
    
    Maps a number from one range to another.
    """
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function.
    
    Constrain a value to be within a range.
    """
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing serial communication."""
    
    def __init__(self):
        self.buffer = []
        self.baud_rate = 9600
        self.enabled = True
    
    def begin(self, baud_rate=9600):
        """Initialize UART with specified baud rate."""
        self.baud_rate = baud_rate
        self.buffer = []
    
    def print(self, data):
        """Print data to UART buffer."""
        if self.enabled:
            self.buffer.append(str(data))
    
    def println(self, data):
        """Print data with newline to UART buffer."""
        if self.enabled:
            self.buffer.append(str(data) + "\n")
    
    def available(self):
        """Check if data is available to read."""
        return len(self.buffer) > 0
    
    def read(self):
        """Read data from UART buffer."""
        if self.buffer:
            return self.buffer.pop(0)
        return None
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = []
