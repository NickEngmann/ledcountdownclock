"""Mock implementations for Arduino functions and hardware."""


class ArduinoConstants:
    """Provides Arduino-like constants for testing."""
    def __init__(self):
        self.HIGH = 1
        self.LOW = 0
        self.INPUT = 0
        self.OUTPUT = 1


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing serial communication."""
    def __init__(self):
        self.buffer = ""
        self.received = []
        self.baud_rate = 9600
    
    def begin(self, baud_rate):
        """Initialize UART with specified baud rate."""
        self.baud_rate = baud_rate
    
    def print(self, text):
        """Simulate printing to UART."""
        self.received.append(str(text))
    
    def println(self, text):
        """Simulate printing with newline to UART."""
        self.received.append(str(text) + "\n")
    
    def write(self, data):
        """Simulate writing data to UART."""
        if isinstance(data, str):
            self.buffer += data
        elif isinstance(data, int):
            self.buffer += chr(data)
        return len(data) if isinstance(data, str) else 1
    
    def available(self):
        """Check if data is available to read."""
        return len(self.buffer) > 0
    
    def read(self):
        """Read one byte from the buffer."""
        if self.buffer:
            char = self.buffer[0]
            self.buffer = self.buffer[1:]
            return ord(char)
        return -1
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = ""
