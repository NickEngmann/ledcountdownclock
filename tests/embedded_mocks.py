"""Mock implementations for Arduino/embedded C functions."""


class MockUART:
    """Mock UART interface for testing."""
    
    def __init__(self):
        self.buffer = b""
        self.received = b""
    
    def write(self, data):
        """Write data to the UART."""
        self.buffer += data
        return len(data)
    
    def read(self, size=-1):
        """Read data from the UART."""
        if size == -1:
            result = self.received
            self.received = b""
            return result
        result = self.received[:size]
        self.received = self.received[size:]
        return result
    
    def available(self):
        """Return number of bytes available for reading."""
        return len(self.received)
    
    def flush(self):
        """Flush the UART buffer."""
        pass


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Map a value from one range to another (Arduino style)."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Constrain a value to be within a range (Arduino style)."""
    if x < a:
        return a
    if x > b:
        return b
    return x
