"""Mock implementations for Arduino functions and hardware."""


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Map a value from one range to another (Arduino map function)."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Constrain a value between min and max (Arduino constrain function)."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART interface for testing serial communication."""
    
    def __init__(self):
        self.buffer = []
        self.received = []
    
    def write(self, data):
        """Simulate writing data via UART."""
        if isinstance(data, bytes):
            self.received.extend(data)
        else:
            self.received.append(data)
    
    def read(self, size=1):
        """Simulate reading data from UART."""
        result = self.buffer[:size]
        self.buffer = self.buffer[size:]
        return bytes(result) if result else b''
    
    def available(self):
        """Return number of bytes available for reading."""
        return len(self.buffer)
    
    def clear(self):
        """Clear the buffers."""
        self.buffer = []
        self.received = []
