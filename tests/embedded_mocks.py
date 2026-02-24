"""Mock functions for Arduino/C embedded testing.

Provides Python re-implementations of Arduino functions used in the main code.
"""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function.
    
    Maps a number from one range to another.
    Handles edge case where in_min == in_max to avoid division by zero.
    """
    if in_min == in_max:
        # When input range is a single point, return midpoint of output range
        return (out_min + out_max) // 2
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function.
    
    Constrains a value to be within a specified range.
    """
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing serial communication."""
    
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
            self.buffer.append(data.decode('utf-8', errors='ignore'))
        return len(data)
    
    def read(self, size=1):
        """Read data from the buffer."""
        if not self.buffer:
            return b''
        data = self.buffer.pop(0)
        return data[:size].encode() if isinstance(data, str) else data[:size]
    
    def readall(self):
        """Read all data from the buffer."""
        result = ''.join(self.buffer)
        self.buffer = []
        return result.encode() if result else b''
    
    def readline(self):
        """Read a line from the buffer."""
        if not self.buffer:
            return b''
        data = self.buffer.pop(0)
        if '\n' in data:
            line, remaining = data.split('\n', 1)
            if remaining:
                self.buffer.insert(0, remaining)
            return line.encode()
        return data.encode()
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = []
    
    def close(self):
        """Close the mock connection."""
        self.open = False
