"""embedded_mocks.py — Mock implementations for Arduino functions."""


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
        self.open = True
    
    def write(self, data):
        """Write data to the buffer."""
        if isinstance(data, str):
            self.buffer.extend(data.encode())
        else:
            self.buffer.extend(data)
        return len(data)
    
    def read(self, size=1):
        """Read data from the buffer."""
        result = bytes(self.buffer[:size])
        self.buffer = self.buffer[size:]
        return result
    
    def readall(self):
        """Read all data from the buffer."""
        result = bytes(self.buffer)
        self.buffer = []
        return result
    
    def readline(self):
        """Read a line from the buffer."""
        if b'\n' in self.buffer:
            idx = self.buffer.index(b'\n') + 1
            result = bytes(self.buffer[:idx])
            self.buffer = self.buffer[idx:]
            return result
        return b''
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = []
    
    def close(self):
        """Close the mock UART."""
        self.open = False
