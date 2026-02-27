"""Mock implementations for Arduino/embedded C functions."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    if x < a:
        return a
    elif x > b:
        return b
    return x


class MockUART:
    """Mock UART for testing serial communication."""
    
    def __init__(self):
        self.buffer = ""
        self.received = []
    
    def write(self, data):
        """Simulate writing to UART."""
        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')
        self.buffer += data
    
    def read(self, size=-1):
        """Simulate reading from UART."""
        if size == -1:
            result = self.buffer
            self.buffer = ""
            return result.encode() if result else b""
        result = self.buffer[:size]
        self.buffer = self.buffer[size:]
        return result.encode() if result else b""
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = ""
    
    def available(self):
        """Return number of bytes available for reading."""
        return len(self.buffer)
