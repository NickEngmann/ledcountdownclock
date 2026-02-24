"""Mock utilities for Arduino/embedded C testing.

Provides Python implementations of Arduino functions and mocks for
hardware interfaces to enable testing without physical hardware.
"""
import pytest
from unittest.mock import MagicMock


class MockUART:
    """Mock UART serial communication for testing."""
    
    def __init__(self, port=None, baudrate=9600, timeout=1):
        self.port = port
        self.baudrate = baudrate
        self.timeout = timeout
        self._buffer = b''
        self._open = True
    
    def write(self, data):
        """Write data to the mock buffer."""
        if isinstance(data, str):
            data = data.encode()
        self._buffer += data
        return len(data)
    
    def read(self, size=1):
        """Read data from the buffer."""
        if len(self._buffer) == 0:
            return b''
        result = self._buffer[:size]
        self._buffer = self._buffer[size:]
        return result
    
    def readall(self):
        """Read all buffered data."""
        result = self._buffer
        self._buffer = b''
        return result
    
    def readline(self):
        """Read a line from the buffer."""
        if b'\n' in self._buffer:
            idx = self._buffer.index(b'\n') + 1
            result = self._buffer[:idx]
            self._buffer = self._buffer[idx:]
            return result
        return b''
    
    def flush(self):
        """Flush the buffer."""
        self._buffer = b''
    
    def close(self):
        """Close the mock connection."""
        self._open = False
    
    @property
    def is_open(self):
        """Check if the mock connection is open."""
        return self._open
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


def arduino_map(x, in_min, in_max, out_min, out_max):
    """Python re-implementation of Arduino's map() function.
    
    Maps a number from one range to another.
    
    Args:
        x: The number to map.
        in_min: The lower bound of the input range.
        in_max: The upper bound of the input range.
        out_min: The lower bound of the output range.
        out_max: The upper bound of the output range.
    
    Returns:
        The mapped value.
    """
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


def arduino_constrain(x, a, b):
    """Python re-implementation of Arduino's constrain() function.
    
    Constrain a value to be within a range.
    
    Args:
        x: The value to constrain.
        a: The minimum value of the range.
        b: The maximum value of the range.
    
    Returns:
        The constrained value.
    """
    return max(a, min(x, b))


def setup_mock_serial(monkeypatch):
    """Setup mocks for serial module.
    
    Args:
        monkeypatch: pytest's monkeypatch fixture.
    
    Returns:
        MockUART class for creating mock serial connections.
    """
    mock_serial = MagicMock()
    mock_serial.Serial = MockUART
    return mock_serial
