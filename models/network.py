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
    type_zone: zone_types
    max_capacity: int = Field(ge=1)

    def identify(self):
        return f"hub: {self.name}"

class Connections(BaseModel):
    name: str = Field(min_length=1)
    zone_a: Zone
    zone_b: Zone

    def identify(self):
        return f"connection: {self.zone_a.name}-{self.zone_b.name}"