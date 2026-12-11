from pydantic import BaseModel, Field # type: ignore
from enum import Enum

class zone_types(str, Enum):
    START_ZONE = "start_zone"
    END_ZONE = "end_zone"
    NORMAL = "normal"
    BLOCKED = "blocked"
    RESTRICTED = "restricted"
    PRIORITY = "priority"

class Zone(BaseModel):
    name: str = Field(min_length=1)
    coord: tuple[int, int]
    color: str | None
    type: zone_types | None
    max_capacity: int | None = Field(default=1,ge=1)

    def identify(self):
        return f"hub: {self.name}"