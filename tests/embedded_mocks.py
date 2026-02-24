"""Mock modules for embedded C testing.

Provides Python re-implementations of Arduino functions and hardware mocks
to enable pytest testing of embedded algorithms.
"""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino map() function."""
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino constrain() function."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing serial communication."""
    
    def __init__(self, port=None, baudrate=9600):
        self.port = port
        self.baudrate = baudrate
        self.buffer = []
        self.connected = False
    
    def begin(self, baudrate):
        """Initialize UART with specified baudrate."""
        self.baudrate = baudrate
        self.connected = True
        return True
    
    def write(self, data):
        """Write data to the buffer."""
        if isinstance(data, str):
            self.buffer.extend(data.encode())
        elif isinstance(data, bytes):
            self.buffer.extend(data)
        elif isinstance(data, int):
            self.buffer.append(data)
        return len(data) if isinstance(data, (bytes, str)) else 1
    
    def read(self, size=1):
        """Read data from the buffer."""
        result = bytes(self.buffer[:size])
        self.buffer = self.buffer[size:]
        return result
    
    def available(self):
        """Return number of bytes available for reading."""
        return len(self.buffer)
    
    def flush(self):
        """Clear the buffer."""
        self.buffer = []
