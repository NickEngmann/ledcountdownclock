"""Mock implementations for Arduino/embedded C functions."""

import random


class ArduinoConstants:
    """Provides Arduino-like constants for testing."""
    HIGH = 1
    LOW = 0
    INPUT = 0
    OUTPUT = 1
    INPUT_PULLUP = 2


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino's map() function."""
    return (x - in_min) * (out_max - out_min) // (in_max - in_min) + out_min


def arduino_constrain(x, a, b):
    """Re-implementation of Arduino's constrain() function."""
    if x < a:
        return a
    elif x > b:
        return b
    return x


def random_range(low, high):
    """Mock for Arduino's random() function with range."""
    return random.randint(low, high)


def random_seed(seed):
    """Mock for Arduino's randomSeed() function."""
    random.seed(seed)


class SPI:
    """Mock SPI class for testing."""
    @staticmethod
    def transfer(data):
        """Mock SPI transfer."""
        return data


class DigitalPin:
    """Mock digital pin for testing."""
    def __init__(self, pin):
        self.pin = pin
        self.value = 0
    
    def write(self, value):
        self.value = value
    
    def read(self):
        return self.value


class MockUART:
    """Mock UART for testing serial communication."""
    def __init__(self, port=0, baud_rate=9600):
        self.port = port
        self.baud_rate = baud_rate
        self.buffer = []
        self.enabled = False
    
    def begin(self, baud_rate):
        """Initialize UART with specified baud rate."""
        self.baud_rate = baud_rate
        self.enabled = True
    
    def write(self, data):
        """Write data to UART buffer."""
        if isinstance(data, str):
            self.buffer.extend(data.encode())
        elif isinstance(data, bytes):
            self.buffer.extend(data)
        elif isinstance(data, int):
            self.buffer.append(data)
    
    def read(self):
        """Read data from UART buffer."""
        if self.buffer:
            return self.buffer.pop(0)
        return -1
    
    def available(self):
        """Check if data is available in buffer."""
        return len(self.buffer)
    
    def flush(self):
        """Clear the buffer."""
        self.buffer = []
    
    def println(self, data):
        """Write data with newline."""
        self.write(data)
        self.write('\n')
