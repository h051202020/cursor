"""Pytest shared fixtures configuration for the tests package."""
from app.config import Settings


def test_default_settings_load():
    s = Settings()
    assert s.symbol == "588200"
    assert s.position_step_options == [0.2, 0.3]
