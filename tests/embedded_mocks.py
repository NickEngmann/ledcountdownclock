"""Mock implementations for Arduino functions used in testing."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    return max(a, min(x, b))


class MockUART:
    """Mock for UART communication testing."""
    def __init__(self):
        self.buffer = ""
        self.baud_rate = None
    
    def begin(self, baud_rate):
        """Initialize UART with given baud rate."""
        self.baud_rate = baud_rate
        self.buffer = ""
    
    def print(self, data):
        """Print data to buffer."""
        self.buffer += str(data)
    
    def println(self, data):
        """Print data with newline to buffer."""
        self.buffer += str(data) + "\n"
    
    def available(self):
        """Return available bytes to read."""
        return len(self.buffer)
    
    def read(self):
        """Read and return one byte from buffer."""
        if self.buffer:
            char = self.buffer[0]
            self.buffer = self.buffer[1:]
            return ord(char)
        return -1
    
    def clear_buffer(self):
        """Clear the buffer."""
        self.buffer = ""
