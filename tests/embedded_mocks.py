"""Mock functions for Arduino embedded C testing.

This module re-implements Arduino core functions in Python for testing purposes.
"""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing serial communication."""
    
    def __init__(self):
        self.buffer = []
        self.available_count = 0
    
    def write(self, data):
        """Write data to the mock buffer."""
        if isinstance(data, str):
            self.buffer.extend(ord(c) for c in data)
        else:
            self.buffer.extend(data)
        self.available_count += len(data)
    
    def read(self):
        """Read and return one byte from buffer."""
        if self.buffer:
            self.available_count -= 1
            return self.buffer.pop(0)
        return None
    
    def available(self):
        """Return number of available bytes."""
        return self.available_count
    
    def reset(self):
        """Clear the buffer."""
        self.buffer = []
        self.available_count = 0
