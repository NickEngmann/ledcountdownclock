"""Mock functions for Arduino/embedded C testing.

This file re-implements Arduino core functions that are used in the main
source code, so they can be tested from Python.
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
        self.buffer = ""
    
    def write(self, data):
        self.buffer += str(data)
    
    def read(self):
        if self.buffer:
            return self.buffer.pop(0)
        return None
    
    def flush(self):
        self.buffer = ""
