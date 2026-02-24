"""Mock implementations for Arduino functions used in testing."""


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
    
    def begin(self, baud_rate):
        self.baud_rate = baud_rate
        self.buffer = ""
    
    def print(self, data):
        if isinstance(data, int):
            self.buffer += str(data)
        else:
            self.buffer += str(data)
    
    def println(self, data):
        self.print(data)
        self.buffer += "\n"
    
    def get_buffer(self):
        return self.buffer
    
    def clear_buffer(self):
        self.buffer = ""
