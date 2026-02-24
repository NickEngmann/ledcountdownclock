"""Mock functions for Arduino embedded C testing.

These functions re-implement Arduino core functions in Python for testing purposes.
"""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Map a value from one range to another (Arduino map function)."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Constrain a value to be within a range (Arduino constrain function)."""
    if x < a:
        return a
    elif x > b:
        return b
    return x


class MockUART:
    """Mock UART interface for testing serial communication."""
    
    def __init__(self):
        self.buffer = ""
        self.received = []
    
    def begin(self, baudrate):
        """Initialize UART with given baudrate."""
        self.baudrate = baudrate
        self.buffer = ""
    
    def write(self, data):
        """Write data to UART."""
        if isinstance(data, str):
            self.buffer += data
        elif isinstance(data, bytes):
            self.buffer += data.decode('utf-8', errors='ignore')
    
    def print(self, data):
        """Print data to UART buffer."""
        self.buffer += str(data)
    
    def println(self, data):
        """Print data with newline to UART buffer."""
        self.buffer += str(data) + "\n"
    
    def available(self):
        """Check if data is available to read."""
        return len(self.buffer)
    
    def read(self):
        """Read data from UART buffer."""
        if self.buffer:
            char = self.buffer[0]
            self.buffer = self.buffer[1:]
            return char
        return -1
    
    def clear_buffer(self):
        """Clear the UART buffer."""
        self.buffer = ""
