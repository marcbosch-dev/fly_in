from pydantic import BaseModel, Field # type: ignore
from .zone import Zone

class Connection(BaseModel):
    name: str = Field(min_length=1)
    zone_a: Zone
    zone_b: Zone
    max_link_capacity: int | None

    def identify(self):
        return f"connection: {self.zone_a.name}-{self.zone_b.name}"