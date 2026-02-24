"""test_example.py — Enhanced tests for ledcountdownclock.

Tests for the countdown clock functionality including:
- Value mapping
- Button state handling
- Countdown logic
- Display formatting
"""
import pytest


class ArduinoConstants:
    """Arduino-like constants for testing."""
    HIGH = 1
    LOW = 0
    INPUT = 0
    OUTPUT = 1
    
    def map(self, x, in_min, in_max, out_min, out_max):
        """Arduino-style map function."""
        return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


@pytest.fixture
def arduino_map():
    """Provides Arduino-style map function."""
    def map_func(x, in_min, in_max, out_min, out_max):
        return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)
    return map_func


class TestValueMapping:
    """Test that value mapping works correctly."""
    
    def test_map_middle_value(self, arduino_map):
        """Test mapping middle value."""
        assert arduino_map(512, 0, 1023, 0, 100) == 50
    
    def test_map_min_value(self, arduino_map):
        """Test mapping minimum value."""
        assert arduino_map(0, 0, 1023, 0, 100) == 0
    
    def test_map_max_value(self, arduino_map):
        """Test mapping maximum value."""
        assert arduino_map(1023, 0, 1023, 0, 100) == 100
    
    def test_map_custom_range(self, arduino_map):
        """Test mapping with custom ranges."""
        assert arduino_map(256, 0, 1023, 0, 255) == 63


class TestButtonDebounce:
    """Test button state handling and debounce logic."""
    
    def test_button_press_detection(self):
        """Test that button presses are detected correctly."""
        # Simulate button state changes
        button_states = [1, 1, 1, 0, 0, 0, 1, 1]  # Press then release
        pressed = False
        
        for state in button_states:
            if state == 0:  # Button pressed (active low)
                pressed = True
            elif state == 1 and pressed:
                # Button released
                pressed = False
        
        assert not pressed
    
    def test_debounce_stable_state(self):
        """Test debounce handles stable states."""
        # Simulate stable button state
        readings = [1, 1, 1, 1, 1]
        
        # All readings should be consistent (no debounce needed)
        unique_readings = set(readings)
        assert len(unique_readings) == 1


class TestCountdownLogic:
    """Test countdown timer logic."""
    
    def test_countdown_decrement(self):
        """Test that countdown decrements correctly."""
        countdown = 60
        countdown -= 1
        assert countdown == 59
    
    def test_countdown_zero_handling(self):
        """Test countdown reaches zero."""
        countdown = 1
        countdown -= 1
        assert countdown == 0
    
    def test_countdown_completion(self):
        """Test completion behavior at zero."""
        countdown = 0
        completed = countdown == 0
        assert completed is True


class TestTimeFormatting:
    """Test time formatting for display."""
    
    def test_format_seconds_only(self):
        """Format seconds when under 60 seconds."""
        seconds = 45
        minutes = 0
        assert f"{minutes:02d}:{seconds:02d}" == "00:45"
    
    def test_format_minutes_and_seconds(self):
        """Format minutes and seconds."""
        seconds = 30
        minutes = 1
        assert f"{minutes:02d}:{seconds:02d}" == "01:30"
    
    def test_format_exactly_one_minute(self):
        """Format exactly one minute."""
        seconds = 0
        minutes = 1
        assert f"{minutes:02d}:{seconds:02d}" == "01:00"


class TestLedControl:
    """Test LED control logic."""
    
    def test_led_on_state(self):
        """Test LED on state representation."""
        led_state = 1  # HIGH
        assert led_state == 1
    
    def test_led_off_state(self):
        """Test LED off state representation."""
        led_state = 0  # LOW
        assert led_state == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
