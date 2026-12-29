from pydantic import BaseModel, Field, PrivateAttr, model_validator
from pydantic import ValidationInfo
from enum import Enum
from typing import Self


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
    PURPLE = "purple"
    BLACK = "black"
    BROWN = "brown"
    MAROON = "maroon"
    GOLD = "gold"
    DARKRED = "darkred"
    VIOLET = "violet"
    CRIMSON = "crimson"
    RAINBOW = "rainbow"


class Zone(BaseModel):
    name: str = Field(min_length=1)
    coord: tuple[int, int]
    color: color_type | None
    type: zone_types
    max_capacity: int | None = Field(default=1, ge=1)
    _turn_movement_cost: int = PrivateAttr(default=1)

    def identify(self) -> str:
        return f"hub: {self.name}"

    @model_validator(mode="after")
    def movement_cost_definer(self) -> Self:
        if self.type == zone_types.RESTRICTED:
            self._turn_movement_cost = 2
        return self

    @model_validator(mode="after")
    def max_capacity_definer(self, info: ValidationInfo) -> Self:
        if self.type in (zone_types.START_ZONE, zone_types.END_ZONE):
            if info.context is not None:
                self.max_capacity = info.context.get("nb_drones")
        return self

    @property
    def get_turn_movement_cost(self) -> int:
        return self._turn_movement_cost
