"""Mock implementations for Arduino functions used in testing.

These functions mimic the behavior of Arduino's built-in functions
so they can be tested in Python.
"""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Map a value from one range to another.
    
    This mimics Arduino's map() function which maps a value from
    one range to another.
    """
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Constrain a value to be within a range.
    
    This mimics Arduino's constrain() function which limits a value
    to be within a specified range.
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
    
    def begin(self, baud_rate):
        """Initialize UART with specified baud rate."""
        self.baud_rate = baud_rate
        return True
    
    def write(self, data):
        """Write data to the buffer."""
        if isinstance(data, str):
            self.buffer.append(data)
        elif isinstance(data, bytes):
            self.buffer.append(data.decode('utf-8', errors='ignore'))
        return len(data)
    
    def read(self):
        """Read data from the received queue."""
        if self.received:
            return self.received.pop(0)
        return None
    
    def available(self):
        """Check if data is available to read."""
        return len(self.received) > 0
    
    def println(self, data):
        """Write data followed by newline."""
        return self.write(str(data) + "\n")
    
    def print(self, data):
        """Write data without newline."""
        return self.write(str(data))
