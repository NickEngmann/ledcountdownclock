"""Mock functions for Arduino/embedded C testing.

Provides Python re-implementations of Arduino core functions
that can be tested in a standard Python environment.
"""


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
    
    def read(self):
        """Simulate reading data."""
        if self.buffer:
            return self.buffer.pop(0)
        return None
    
    def available(self):
        """Return number of available bytes."""
        return len(self.buffer)
    
    def reset(self):
        """Clear the buffer."""
        self.buffer = []
