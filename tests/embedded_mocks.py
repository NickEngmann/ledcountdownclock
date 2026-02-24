"""Mock functions for Arduino/embedded C testing.

This module re-implements core Arduino functions that are used in the
embedded C code so they can be tested in Python.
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
        self.received = []
    
    def begin(self, baudrate):
        self.baudrate = baudrate
    
    def print(self, data):
        if isinstance(data, int):
            data = str(data)
        self.buffer.append(data)
    
    def println(self, data):
        if isinstance(data, int):
            data = str(data)
        self.buffer.append(str(data) + '\n')
    
    def write(self, data):
        if isinstance(data, str):
            self.buffer.append(data)
        elif isinstance(data, int):
            self.buffer.append(chr(data))
    
    def read(self):
        if self.received:
            return self.received.pop(0)
        return -1
    
    def available(self):
        return len(self.received)
    
    def flush(self):
        self.buffer = []
    
    def get_output(self):
        return ''.join(self.buffer)
