from pydantic import BaseModel, Field
from .zone import Zone
from .drone import Drone
from .connection import Connection


class Map(BaseModel):
    drones: list[Drone]
    zones: list[Zone]
    connections: list[Connection]
    neighbors: dict[str, list[tuple[Zone, Connection]]] | None = Field(default={})
    

    def identify(self) -> None:
        print("== Map Items ==")
        print("Drones ==")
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
        if self.neighbors:
            print("\nNeighbors==")
            for k, v in self.neighbors.items():
                print(f"{k}:")
                for n, i in enumerate(v):
                    print(f"\t{n + 1} -> {i[0].name}")
