"""Mock implementations for Arduino/embedded C functions.

These mocks allow testing embedded C algorithms in Python by re-implementing
the core logic found in .ino/.cpp/.h files.
"""


class MockUART:
    """Mock for UART/Serial communication."""
    
    def __init__(self):
        self.buffer = ""
        self.received = []
    
    def write(self, data):
        """Write data to the buffer."""
        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')
        self.buffer += data
    
    def read(self, size=-1):
        """Read data from the buffer."""
        if size == -1:
            result = self.buffer
            self.buffer = ""
            return result.encode() if result else b""
        result = self.buffer[:size]
        self.buffer = self.buffer[size:]
        return result.encode() if result else b""
    
    def available(self):
        """Return number of bytes available for reading."""
        return len(self.buffer)
    
    def flush(self):
        """Clear the buffer."""
        self.buffer = ""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function.
    
    Maps a number from one range to another.
    """
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function.
    
    Constrain a value to be within a range.
    """
    if x < a:
        return a
    elif x > b:
        return b
    return x
