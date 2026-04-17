from pydantic import BaseModel, Field, field_validator


class Settings(BaseModel):
    symbol: str = Field(default="588200", min_length=6, max_length=6, pattern=r"^\d{6}$")
    position_step_options: list[float] = Field(default_factory=lambda: [0.2, 0.3])

    @field_validator("position_step_options")
    @classmethod
    def validate_position_step_options(cls, values: list[float]) -> list[float]:
        if any(value <= 0 or value > 1 for value in values):
            raise ValueError("each position_step_options value must be in (0, 1]")
        return values
