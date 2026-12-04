from pydantic import BaseModel, Field # type: ignore
from .zone import Zone

class Map(BaseModel):
    zones: dict["str", Zone]