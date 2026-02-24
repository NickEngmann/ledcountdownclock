"""Mock functions for Arduino embedded C testing.

This module provides Python implementations of Arduino functions
that are used in the embedded code, allowing them to be tested
in Python.
"""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Arduino map() function - re-maps a number from one range to another."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Arduino constrain() function - constrains a value to a specified range."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing serial communication."""
    
    def __init__(self):
        self.buffer = []
        self.received = []
    
    def begin(self, baud_rate):
        """Initialize UART with specified baud rate."""
        self.baud_rate = baud_rate
        return True
    
    def write(self, data):
        """Write data to the buffer."""
        if isinstance(data, str):
            self.buffer.extend(data)
        elif isinstance(data, int):
            self.buffer.append(chr(data))
        return len(data) if isinstance(data, str) else 1
    
    def available(self):
        """Check if data is available to read."""
        return len(self.received) > 0
    
    def read(self):
        """Read data from the buffer."""
        if self.received:
            return self.received.pop(0)
        return -1
    
    def readString(self):
        """Read string from buffer."""
        result = ''.join(self.received)
        self.received = []
        return result
    
    def println(self, data):
        """Write data with newline."""
        return self.write(str(data) + '\n')
    
    def print(self, data):
        """Write data without newline."""
        return self.write(str(data))
