"""Mock implementations for Arduino/embedded C functions."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    if x < a:
        return a
    elif x > b:
        return b
    return x


class MockUART:
    """Mock UART interface for testing."""
    
    def __init__(self):
        self.buffer = b""
        self.baud_rate = 9600
        self.enabled = True
    
    def begin(self, baud_rate=9600):
        """Initialize UART with specified baud rate."""
        self.baud_rate = baud_rate
        self.enabled = True
    
    def write(self, data):
        """Write data to UART buffer."""
        if isinstance(data, str):
            data = data.encode()
        self.buffer += data
        return len(data)
    
    def read(self, size=1):
        """Read data from UART buffer."""
        result = self.buffer[:size]
        self.buffer = self.buffer[size:]
        return result
    
    def available(self):
        """Return number of bytes available for reading."""
        return len(self.buffer)
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = b""
