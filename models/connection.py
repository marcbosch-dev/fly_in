from pydantic import BaseModel, Field
from .zone import Zone


class Connection(BaseModel):
    name: str = Field(min_length=1)
    zone_a: Zone
    zone_b: Zone
    max_link_capacity: int | None = Field(default=1)

    def identify(self) -> str:
        return f"connection: {self.zone_a.name}-{self.zone_b.name}"
