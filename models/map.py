from pydantic import BaseModel, Field # type: ignore
from .zone import Zone
from .drone import Drone
from .connection import Connection

class Map(BaseModel):
    drones: list[Drone]
    zones: list[Zone]
    connections: list[Connection]

    def identify(self) -> None:
        print("== Map Items ==")
        print("\nDrones ==")
        for d in self.drones:
            print(f"{d} ", end="")
        print("\n\nZones ==")
        for z in self.zones:
            print(z)
        print("\nConnections ==")
        for c in self.connections:
            print(c.name)
            print(f"\t{c.zone_a}")
            print(f"\t{c.zone_b}")