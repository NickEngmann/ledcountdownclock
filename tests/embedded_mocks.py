"""Mock implementations for Arduino/embedded C functions.

This module provides Python re-implementations of Arduino functions that
cannot be directly imported from C/C++ source files.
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
        a: Minimum allowed value
        b: Maximum allowed value
    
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
        self.buffer = []
        self.received = []
    
    def write(self, data):
        """Write data to the buffer."""
        if isinstance(data, str):
            self.buffer.append(data)
        elif isinstance(data, bytes):
            self.buffer.append(data.decode('utf-8', errors='ignore'))
        return len(data)
    
    def read(self):
        """Read data from the received buffer."""
        if self.received:
            return self.received.pop(0)
        return b''
    
    def available(self):
        """Check if data is available to read."""
        return len(self.received)
    
    def print(self, data):
        """Print data to buffer."""
        self.buffer.append(str(data))
    
    def println(self, data):
        """Print data with newline to buffer."""
        self.buffer.append(str(data) + '\n')
    
    def get_buffer(self):
        """Get all buffered output."""
        return ''.join(self.buffer)
    
    def clear_buffer(self):
        """Clear the buffer."""
        self.buffer = []
    
    def add_received(self, data):
        """Add data to the received queue (simulating incoming data)."""
        if isinstance(data, str):
            self.received.append(data.encode('utf-8'))
        else:
            self.received.append(data)
