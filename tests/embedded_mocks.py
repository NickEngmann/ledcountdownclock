"""Mock implementations of Arduino functions and core algorithms."""
import sys
import os
from unittest.mock import MagicMock

# Mock Arduino serial modules
for mod_name in ['serial', 'serial.tools', 'serial.tools.list_ports',
                 'pyserial', 'pyfirmata', 'pyfirmata2']:
    sys.modules[mod_name] = MagicMock()


class ArduinoConstants:
    """Provides Arduino-style constants for Python re-implementations."""
    HIGH = 1
    LOW = 0
    INPUT = 0
    OUTPUT = 1
    INPUT_PULLUP = 2
    A0, A1, A2, A3, A4, A5 = range(14, 20)

    @staticmethod
    def map_value(x, in_min, in_max, out_min, out_max):
        """Arduino map() function."""
        return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)

    @staticmethod
    def constrain(x, a, b):
        """Arduino constrain() function."""
        return max(a, min(x, b))


class MockSerial:
    """Mock for Arduino Serial communication."""
    def __init__(self):
        self.buffer = []
        self.output = []

    def print(self, data):
        self.output.append(str(data))

    def println(self, data):
        self.output.append(str(data) + '\n')

    def begin(self, baudrate):
        pass

    def available(self):
        return len(self.buffer) > 0

    def read(self):
        if self.buffer:
            return self.buffer.pop(0)
        return -1


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Re-implementation of Arduino map() function."""
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


def constrain(x, a, b):
    """Re-implementation of Arduino constrain() function."""
    return max(a, min(x, b))


# Alias for test compatibility
arduino_constrain = constrain


def setup_mocks():
    """Set up common mocks for embedded testing."""
    serial_mock = MockSerial()
    return {'serial': serial_mock, 'constants': ArduinoConstants()}


class MockUART:
    """Mock for UART/Serial communication."""
    def __init__(self):
        self.tx_buffer = []
        self.rx_buffer = []
        self.baud_rate = 9600

    def begin(self, baudrate=9600):
        """Initialize UART with specified baud rate."""
        self.baud_rate = baudrate
        return True

    def write(self, data):
        """Write data to TX buffer."""
        if isinstance(data, str):
            self.tx_buffer.extend(data.encode())
        elif isinstance(data, bytes):
            self.tx_buffer.extend(data)
        elif isinstance(data, int):
            self.tx_buffer.append(data)
        return len(data) if hasattr(data, '__len__') else 1

    def read(self):
        """Read data from RX buffer."""
        if self.rx_buffer:
            return self.rx_buffer.pop(0)
        return -1

    def available(self):
        """Return number of bytes available in RX buffer."""
        return len(self.rx_buffer)

    def print(self, data):
        """Print data (non-blocking)."""
        self.write(str(data))

    def println(self, data):
        """Print data with newline."""
        self.write(str(data) + '\n')

    def flush(self):
        """Flush buffers."""
        self.tx_buffer.clear()
        self.rx_buffer.clear()
