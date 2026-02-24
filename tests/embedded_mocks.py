"""Mock implementations of Arduino functions for testing."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing serial communication."""
    
    def __init__(self, port=None, baudrate=9600):
        self.port = port
        self.baudrate = baudrate
        self.buffer = []
        self.is_open = True
    
    def write(self, data):
        """Simulate writing data."""
        if isinstance(data, str):
            self.buffer.append(data)
        elif isinstance(data, bytes):
            self.buffer.append(data.decode('utf-8', errors='ignore'))
        return len(data)
    
    def read(self, size=1):
        """Simulate reading data."""
        if not self.buffer:
            return b''
        data = self.buffer.pop(0)
        return data[:size].encode() if isinstance(data, str) else data[:size]
    
    def readlines(self):
        """Simulate reading multiple lines."""
        if not self.buffer:
            return []
        return [line.encode() if isinstance(line, str) else line for line in self.buffer.pop(0).split('\n')]
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = []
    
    def close(self):
        """Close the mock connection."""
        self.is_open = False
