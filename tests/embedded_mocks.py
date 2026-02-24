"""Embedded system mocks for Arduino testing."""


class ArduinoConstants:
    """Arduino-like constants for testing."""
    def constrain(self, x, a, b):
        """Arduino constrain function."""
        return max(a, min(x, b))

    def map(self, x, in_min, in_max, out_min, out_max):
        """Arduino map function."""
        return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


# Global instances
arduino_map = ArduinoConstants().map
arduino_constrain = ArduinoConstants().constrain


class MockUART:
    """Mock UART for testing serial communication."""
    def __init__(self):
        self.buffer = []
        self.received = []
    
    def write(self, data):
        """Write data to the mock UART."""
        if isinstance(data, str):
            self.buffer.extend(ord(c) for c in data)
        else:
            self.buffer.extend(data)
    
    def read(self, size=1):
        """Read data from the mock UART."""
        result = []
        for _ in range(min(size, len(self.buffer))):
            if self.buffer:
                result.append(self.buffer.pop(0))
        return bytes(result) if result else b''
    
    def available(self):
        """Check if data is available."""
        return len(self.buffer)
