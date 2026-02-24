"""Mock implementations for Arduino/embedded C functions."""


class ArduinoConstants:
    """Provides Arduino-like constants for testing."""
    pass


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    return max(a, min(x, b))


class MockUART:
    """Mock UART for testing serial communication."""
    def __init__(self):
        self.buffer = ""
    
    def write(self, data):
        """Write data to the buffer."""
        if isinstance(data, bytes):
            self.buffer += data.decode('utf-8', errors='ignore')
        else:
            self.buffer += data
        return len(data)
    
    def read(self, size=-1):
        """Read data from the buffer."""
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
