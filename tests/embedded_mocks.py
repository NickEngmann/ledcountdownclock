"""Mock implementations for Arduino/embedded C functions."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing."""
    
    def __init__(self):
        self.buffer = ""
        self.received = []
    
    def begin(self, baudrate):
        """Initialize UART with given baudrate."""
        self.baudrate = baudrate
        self.buffer = ""
    
    def write(self, data):
        """Write data to UART."""
        if isinstance(data, str):
            self.buffer += data
        elif isinstance(data, bytes):
            self.buffer += data.decode('utf-8', errors='ignore')
    
    def read(self):
        """Read from UART buffer."""
        if self.buffer:
            return self.buffer.pop(0) if isinstance(self.buffer, list) else self.buffer[0]
        return None
    
    def available(self):
        """Check if data is available."""
        return len(self.buffer) > 0
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = ""
