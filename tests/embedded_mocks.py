"""Mock implementations for Arduino functions used in testing."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    if x < a:
        return a
    if x > b:
        return b
    return x


class MockUART:
    """Mock UART for testing serial communication."""
    
    def __init__(self):
        self.buffer = []
        self.received = []
    
    def write(self, data):
        """Simulate writing data."""
        if isinstance(data, bytes):
            self.buffer.extend(data)
        else:
            self.buffer.append(data)
    
    def read(self, size=1):
        """Simulate reading data."""
        result = self.buffer[:size]
        self.buffer = self.buffer[size:]
        return bytes(result) if result else b''
    
    def available(self):
        """Return number of bytes available for reading."""
        return len(self.buffer)
    
    def reset(self):
        """Clear the buffer."""
        self.buffer = []
        self.received = []
