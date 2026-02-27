"""Mock functions and classes for Arduino/embedded C testing."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    if x < a:
        return a
    elif x > b:
        return b
    return x


class MockUART:
    """Mock for UART serial communication testing."""
    def __init__(self):
        self.buffer = ""
        self.baud_rate = 9600
    
    def begin(self, baud_rate):
        self.baud_rate = baud_rate
        self.buffer = ""
    
    def print(self, data):
        if isinstance(data, int):
            self.buffer += str(data)
        else:
            self.buffer += str(data)
    
    def println(self, data):
        if isinstance(data, int):
            self.buffer += str(data) + "\n"
        else:
            self.buffer += str(data) + "\n"
    
    def get_buffer(self):
        return self.buffer
    
    def clear_buffer(self):
        self.buffer = ""
