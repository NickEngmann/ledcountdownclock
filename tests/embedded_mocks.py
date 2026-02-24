"""Mock implementations of Arduino functions for testing."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    # Use integer arithmetic like Arduino's map() function
    result = (x - in_min) * (out_max - out_min)
    if result >= 0:
        return result // (in_max - in_min) + out_min
    else:
        return -((-result) // (in_max - in_min)) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART class for testing serial communication."""
    
    def __init__(self):
        self.buffer = []
        self.baud_rate = 9600
        self.enabled = False
    
    def begin(self, baud_rate):
        """Initialize UART with given baud rate."""
        self.baud_rate = baud_rate
        self.enabled = True
        self.buffer = []
    
    def end(self):
        """Disable UART."""
        self.enabled = False
        self.buffer = []
    
    def write(self, data):
        """Write data to buffer."""
        if self.enabled:
            if isinstance(data, str):
                self.buffer.append(data.encode())
            else:
                self.buffer.append(data)
    
    def read(self):
        """Read from buffer if not empty."""
        if self.buffer:
            return self.buffer.pop(0)
        return None
    
    def available(self):
        """Check if data is available."""
        return len(self.buffer) > 0
    
    def flush(self):
        """Clear buffer."""
        self.buffer = []
