"""Mock implementations of Arduino functions for testing."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Map a value from one range to another."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Constrain a value between two bounds."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART for testing serial communication."""
    
    def __init__(self):
        self.buffer = []
        self.baud_rate = 9600
    
    def begin(self, baud_rate):
        """Initialize UART with specified baud rate."""
        self.baud_rate = baud_rate
    
    def print(self, data):
        """Print data to the buffer."""
        self.buffer.append(str(data))
    
    def println(self, data):
        """Print data with newline to the buffer."""
        self.buffer.append(str(data) + "\n")
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = []
    
    def available(self):
        """Check if data is available."""
        return len(self.buffer) > 0
    
    def read(self):
        """Read data from buffer."""
        if self.buffer:
            return self.buffer.pop(0)
        return None
