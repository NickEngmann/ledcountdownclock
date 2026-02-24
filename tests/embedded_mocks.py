"""Mock implementations for Arduino/embedded C functions.

This module provides Python re-implementations of Arduino functions that
are used in the embedded code, allowing them to be tested in Python.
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
        a: Minimum value
        b: Maximum value
    
    Returns:
        The constrained value
    """
    if x < a:
        return a
    elif x > b:
        return b
    else:
        return x


class MockUART:
    """Mock UART interface for testing serial communication."""
    
    def __init__(self, baud_rate=9600):
        self.baud_rate = baud_rate
        self.buffer = []
        self.available_count = 0
    
    def begin(self, baud_rate):
        """Initialize UART with specified baud rate."""
        self.baud_rate = baud_rate
        self.buffer = []
    
    def write(self, data):
        """Write data to the buffer."""
        if isinstance(data, str):
            self.buffer.extend(ord(c) for c in data)
        elif isinstance(data, int):
            self.buffer.append(data)
        self.available_count += len(data) if hasattr(data, '__len__') else 1
    
    def read(self):
        """Read and remove the first byte from buffer."""
        if self.buffer:
            self.available_count -= 1
            return self.buffer.pop(0)
        return -1
    
    def available(self):
        """Return the number of bytes available for reading."""
        return self.available_count
    
    def clear_buffer(self):
        """Clear the receive buffer."""
        self.buffer = []
        self.available_count = 0
