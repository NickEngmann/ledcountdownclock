"""Mock functions for Arduino/embedded C testing.

These functions re-implement Arduino core functions so they can be tested in Python.
"""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Map a value from one range to another (Arduino map function)."""
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


def arduino_constrain(x, a, b):
    """Constrain a value to be within a range (Arduino constrain function)."""
    if x < a:
        return a
    elif x > b:
        return b
    return x


class MockUART:
    """Mock UART interface for testing."""
    
    def __init__(self):
        self.buffer = []
        self.received = []
    
    def write(self, data):
        """Write data to the buffer."""
        if isinstance(data, str):
            self.buffer.append(data)
        elif isinstance(data, bytes):
            self.buffer.append(data.decode('utf-8', errors='ignore'))
    
    def read(self):
        """Read and return data from buffer."""
        if self.buffer:
            return self.buffer.pop(0)
        return None
    
    def flush(self):
        """Flush the buffer."""
        self.buffer = []
    
    def get_output(self):
        """Get all accumulated output."""
        return ''.join(self.buffer)


class MockSPI:
    """Mock SPI interface for testing."""
    
    def __init__(self):
        self.transfers = []
    
    def transfer(self, data):
        """Simulate SPI transfer."""
        self.transfers.append(data)
        return data  # Echo back for testing


class MockGPIO:
    """Mock GPIO interface for testing."""
    
    def __init__(self):
        self.pins = {}
    
    def pinMode(self, pin, mode):
        """Set pin mode."""
        self.pins[pin] = {'mode': mode, 'value': 0}
    
    def digitalWrite(self, pin, value):
        """Set pin value."""
        if pin in self.pins:
            self.pins[pin]['value'] = value
    
    def digitalRead(self, pin):
        """Get pin value."""
        if pin in self.pins:
            return self.pins[pin]['value']
        return 0
