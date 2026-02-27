"""Mock functions for Arduino/embedded C testing."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART for testing serial communication."""
    def __init__(self):
        self.buffer = []
    
    def write(self, data):
        if isinstance(data, bytes):
            self.buffer.extend(data)
        else:
            self.buffer.append(data)
    
    def read(self, size=1):
        result = self.buffer[:size]
        self.buffer = self.buffer[size:]
        return bytes(result) if result else b''
    
    def available(self):
        return len(self.buffer)
    
    def flush(self):
        self.buffer = []
