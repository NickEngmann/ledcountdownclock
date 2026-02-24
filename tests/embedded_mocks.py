"""embedded_mocks.py - Mock implementations for Arduino functions."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function.
    
    Maps a number from one range to another.
    """
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function.
    
    Constrain a value to be within a range.
    """
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing."""
    
    def __init__(self):
        self.buffer = []
        self.baud_rate = 9600
    
    def begin(self, baud_rate):
        """Initialize UART with specified baud rate."""
        self.baud_rate = baud_rate
        self.buffer = []
    
    def print(self, data):
        """Print data to UART buffer."""
        if isinstance(data, int):
            self.buffer.append(str(data))
        else:
            self.buffer.append(data)
    
    def println(self, data):
        """Print data with newline to UART buffer."""
        self.print(data)
        self.buffer.append("\n")
    
    def get_output(self):
        """Get all output from buffer."""
        return "".join(self.buffer)
    
    def clear(self):
        """Clear the buffer."""
        self.buffer = []


class ArduinoConstants:
    """Provides Arduino-like constants for testing."""
    
    HIGH = 1
    LOW = 0
    
    INPUT = 0
    OUTPUT = 1
    INPUT_PULLUP = 2


def setup_uart():
    """Create and return a new MockUART instance."""
    return MockUART()


def map_value(x, in_min, in_max, out_min, out_max):
    """Alias for arduino_map for convenience."""
    return arduino_map(x, in_min, in_max, out_min, out_max)


def constrain_value(x, a, b):
    """Alias for arduino_constrain for convenience."""
    return arduino_constrain(x, a, b)
