"""embedded_mocks.py — Re-implementation of Arduino functions for testing.

These functions mirror the behavior of Arduino's core functions so they can be
tested in Python.
"""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Map a value from one range to another.
    
    Arduino's map() function: maps a number from one range to another.
    """
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Constrain a value to be within a range.
    
    Arduino's constrain() function: constrains a number to be within a range.
    """
    if x < a:
        return a
    elif x > b:
        return b
    return x


class MockUART:
    """Mock for Arduino's Serial/UART communication."""
    
    def __init__(self):
        self.buffer = []
        self.received = []
    
    def write(self, data):
        """Simulate writing data."""
        if isinstance(data, str):
            self.buffer.append(data)
        elif isinstance(data, bytes):
            self.buffer.append(data.decode('utf-8', errors='ignore'))
    
    def read(self):
        """Read and return the next character."""
        if self.received:
            return self.received.pop(0)
        return ''
    
    def readString(self):
        """Read and return the received string."""
        result = ''.join(self.received)
        self.received = []
        return result
    
    def available(self):
        """Check if data is available to read."""
        return len(self.received) > 0
    
    def println(self, data):
        """Write data with a newline."""
        self.write(str(data) + '\n')
    
    def set_input(self, text):
        """Set input text to be returned by read()."""
        self.received = list(text)
