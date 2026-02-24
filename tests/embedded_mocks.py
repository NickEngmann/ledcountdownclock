"""embedded_mocks.py — Arduino-like mocks for testing embedded C++ code."""


class ArduinoConstants:
    """Provides Arduino-like constants for testing."""
    pass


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
        self.enabled = True
    
    def write(self, data):
        """Write data to the mock buffer."""
        if self.enabled:
            self.buffer += str(data)
    
    def read(self, size=-1):
        """Read data from the buffer."""
        if size == -1:
            result = self.buffer
            self.buffer = ""
            return result
        result = self.buffer[:size]
        self.buffer = self.buffer[size:]
        return result
    
    def clear_buffer(self):
        """Clear the buffer."""
        self.buffer = ""
