from pydantic import BaseModel, Field
from enum import Enum


class zone_types(str, Enum):
    START_ZONE = "start_zone"
    END_ZONE = "end_zone"
    NORMAL = "normal"
    BLOCKED = "blocked"
    RESTRICTED = "restricted"
    PRIORITY = "priority"


class color_type(str, Enum):
    BLUE = "blue"
    YELLOW = "yellow"
    CYAN = "cyan"
    GREEN = "green"
    RED = "red"
    ORANGE = "orange"


class Zone(BaseModel):
    name: str = Field(min_length=1)
    coord: tuple[int, int]
    color: color_type | None
    type: zone_types
    max_capacity: int | None = Field(default=1, ge=1)

    def identify(self) -> str:
        return f"hub: {self.name}"
