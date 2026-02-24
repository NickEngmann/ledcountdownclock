"""embedded_mocks.py — Mock implementations of Arduino functions for testing.

This module re-implements Arduino C++ functions in Python so they can be tested
in the Python test environment.
"""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Map a value from one range to another (Arduino map function).
    
    Args:
        x: The value to map
        in_min: Minimum of input range
        in_max: Maximum of input range
        out_min: Minimum of output range
        out_max: Maximum of output range
    
    Returns:
        The mapped value
    """
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Constrain a value to be within a range (Arduino constrain function).
    
    Args:
        x: The value to constrain
        a: Minimum value (if a <= b)
        b: Maximum value (if a <= b)
    
    Returns:
        The constrained value
    """
    if a > b:
        return min(x, a)
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing serial communication."""
    
    def __init__(self):
        self.buffer = ""
        self.received = []
    
    def begin(self, baudrate):
        """Initialize UART with given baudrate."""
        self.baudrate = baudrate
        self.buffer = ""
    
    def print(self, data):
        """Print data to the buffer."""
        self.buffer += str(data)
    
    def println(self, data=""):
        """Print data with newline to the buffer."""
        if data:
            self.buffer += str(data)
        self.buffer += "\n"
    
    def write(self, data):
        """Write data to the buffer."""
        if isinstance(data, str):
            self.buffer += data
        elif isinstance(data, bytes):
            self.buffer += data.decode('utf-8', errors='ignore')
        return len(str(data))
    
    def read(self):
        """Read and return data from buffer."""
        if self.buffer:
            char = self.buffer[0]
            self.buffer = self.buffer[1:]
            return char
        return -1
    
    def available(self):
        """Return number of bytes available to read."""
        return len(self.buffer)
    
    def clear(self):
        """Clear the buffer."""
        self.buffer = ""
