"""Mock implementations for Arduino embedded C functions."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing serial communication."""
    
    def __init__(self):
        self.buffer = b""
        self.received = b""
        self.enabled = True
    
    def write(self, data):
        """Write data to the UART."""
        if isinstance(data, str):
            data = data.encode()
        self.received += data
        return len(data)
    
    def read(self, size=-1):
        """Read data from the UART buffer."""
        if size == -1:
            result = self.buffer
            self.buffer = b""
            return result
        result = self.buffer[:size]
        self.buffer = self.buffer[size:]
        return result
    
    def available(self):
        """Return number of bytes available for reading."""
        return len(self.buffer)
    
    def push_data(self, data):
        """Add data to the receive buffer."""
        if isinstance(data, str):
            data = data.encode()
        self.buffer += data
