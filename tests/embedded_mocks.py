"""Mock implementations for Arduino/embedded C functions."""


class ArduinoConstants:
    """Arduino-like constants for testing."""
    pass


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing."""
    def __init__(self):
        self.buffer = []
    
    def write(self, data):
        self.buffer.append(data)
    
    def read(self):
        if self.buffer:
            return self.buffer.pop(0)
        return None
