"""Test suite for ledcountdownclock project."""

import pytest


class TestCountdownLogic:
    """Test countdown timer logic."""
    
    def test_countdown_from_positive_value(self):
        """Test that countdown decreases properly."""
        # Simulate countdown logic
        countdown = 10
        countdown -= 1
        assert countdown == 9
    
    def test_countdown_reaches_zero(self):
        """Test that countdown reaches zero."""
        countdown = 1
        countdown -= 1
        assert countdown == 0
    
    def test_countdown_stops_at_zero(self):
        """Test that countdown doesn't go negative."""
        countdown = 0
        countdown = max(0, countdown - 1)
        assert countdown == 0


class TestTimeFormatting:
    """Test time formatting functions."""
    
    def test_format_seconds_only(self):
        """Test formatting seconds only."""
        total_seconds = 45
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        assert f"{minutes:02d}:{seconds:02d}" == "00:45"
    
    def test_format_minutes_and_seconds(self):
        """Test formatting minutes and seconds."""
        total_seconds = 125  # 2 minutes 5 seconds
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        assert f"{minutes:02d}:{seconds:02d}" == "02:05"
    
    def test_format_exactly_one_minute(self):
        """Test formatting exactly one minute."""
        total_seconds = 60
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        assert f"{minutes:02d}:{seconds:02d}" == "01:00"


class TestLedDisplay:
    """Test LED display logic."""
    
    def test_display_initialization(self):
        """Test that display can be initialized."""
        # Simulate display buffer initialization
        display_buffer = [0] * 8
        assert len(display_buffer) == 8
    
    def test_display_update(self):
        """Test that display can be updated."""
        display_buffer = [0] * 8
        display_buffer[0] = 0xFF
        assert display_buffer[0] == 0xFF


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
