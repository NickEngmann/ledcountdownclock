"""embedded_mocks.py — Arduino-like mocks for testing embedded C code in Python.

This module provides Python implementations of Arduino functions that are
used in the embedded C code, allowing us to test the logic in Python.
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
        The value mapped to the new range
    """
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Constrain a value to be within a range (Arduino constrain function).
    
    Args:
        x: The value to constrain
        a: Minimum value
        b: Maximum value
    
    Returns:
        The constrained value
    """
    if x < a:
        return a
    elif x > b:
        return b
    return x


class MockUART:
    """Mock UART interface for testing serial communication."""
    
    def __init__(self):
        self.buffer = []
        self.received = []
    
    def begin(self, baudrate):
        """Initialize UART with given baudrate."""
        self.baudrate = baudrate
        return True
    
    def write(self, data):
        """Write data to the buffer."""
        if isinstance(data, str):
            self.buffer.append(data)
        elif isinstance(data, bytes):
            self.buffer.append(data.decode('utf-8', errors='ignore'))
        return len(data)
    
    def print(self, data):
        """Print data to the buffer."""
        self.buffer.append(str(data))
    
    def println(self, data):
        """Print data with newline to the buffer."""
        self.buffer.append(str(data) + '\n')
    
    def available(self):
        """Check if data is available to read."""
        return len(self.received) > 0
    
    def read(self):
        """Read data from the buffer."""
        if self.received:
            return self.received.pop(0)
        return -1
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = []
    
    def get_output(self):
        """Get all output from the buffer."""
        return ''.join(self.buffer)
    
    def clear_output(self):
        """Clear the output buffer."""
        self.buffer = []
