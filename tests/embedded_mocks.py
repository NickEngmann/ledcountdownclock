"""Embedded C mocks for testing Arduino algorithms in Python."""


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
        self.enabled = True
    
    def write(self, data):
        """Write data to the mock buffer."""
        if self.enabled:
            self.buffer.append(data)
    
    def read(self, size=-1):
        """Read data from the buffer."""
        if size == -1:
            result = b''.join(self.buffer)
            self.buffer = []
            return result
        result = b''.join(self.buffer[:size])
        self.buffer = self.buffer[size:]
        return result
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = []
    
    def clear(self):
        """Clear the buffer."""
        self.buffer = []
