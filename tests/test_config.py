import pytest
from pydantic import ValidationError

from app.config import Settings


def test_default_settings_load():
    settings = Settings()
    assert settings.symbol == "588200"
    assert settings.position_step_options == [0.2, 0.3]


@pytest.mark.parametrize(
    "symbol",
    ["", "12345", "1234567", "12AB56", "12 456"],
)
def test_symbol_must_be_six_digit_numeric_string(symbol: str):
    with pytest.raises(ValidationError):
        Settings(symbol=symbol)


@pytest.mark.parametrize("options", [[0], [1.2], [-0.1], [0.2, 1.1], [0.2, 0]])
def test_position_step_options_must_be_in_open_closed_interval(options: list[float]):
    with pytest.raises(ValidationError):
        Settings(position_step_options=options)
