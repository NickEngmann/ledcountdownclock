"""Mock implementations of Arduino functions for testing."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing serial communication."""
    
    def __init__(self):
        self.buffer = []
        self.baud_rate = 9600
        self.enabled = True
    
    def begin(self, baud_rate):
        """Initialize UART with specified baud rate."""
        self.baud_rate = baud_rate
        self.buffer = []
    
    def print(self, data):
        """Print data to the buffer."""
        if self.enabled:
            self.buffer.append(str(data))
    
    def println(self, data):
        """Print data with newline to the buffer."""
        if self.enabled:
            self.buffer.append(str(data) + "\n")
    
    def write(self, data):
        """Write raw data to the buffer."""
        if self.enabled:
            self.buffer.append(data)
    
    def available(self):
        """Check if data is available to read."""
        return len(self.buffer) > 0
    
    def read(self):
        """Read data from buffer."""
        if self.buffer:
            return self.buffer.pop(0)
        return None
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = []
