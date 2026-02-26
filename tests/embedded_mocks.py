"""Mock functions for Arduino/embedded C testing.

Provides Python re-implementations of Arduino functions for testing.
"""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Arduino map() function - re-implemented in Python."""
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


def arduino_constrain(x, a, b):
    """Arduino constrain() function - re-implemented in Python."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART serial port for testing."""
    def __init__(self, port=None, baudrate=9600):
        self.port = port
        self.baudrate = baudrate
        self.buffer = []
        self.open = True
    
    def write(self, data):
        """Write data to the mock buffer."""
        if isinstance(data, str):
            self.buffer.append(data)
        elif isinstance(data, bytes):
            self.buffer.append(data.decode('utf-8', errors='replace'))
        return len(data)
    
    def read(self, size=1):
        """Read data from the buffer."""
        if not self.buffer:
            return b''
        data = self.buffer.pop(0)
        return data[:size] if size else data
    
    def readlines(self):
        """Read all lines from the buffer."""
        lines = []
        while self.buffer:
            lines.append(self.buffer.pop(0))
        return lines
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = []
    
    def close(self):
        """Close the mock port."""
        self.open = False
