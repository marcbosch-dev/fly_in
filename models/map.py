from pydantic import BaseModel, Field, model_validator
from .zone import Zone, zone_types
from .drone import Drone
from .connection import Connection
from typing import Self


class Map(BaseModel):
    drones: list[Drone] = Field(min_length=1)
    zones: list[Zone]
    connections: list[Connection]
    neighbors: dict[str, list[tuple[Zone, Connection]]] = Field(default={})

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

    @model_validator(mode="after")
    def build_graph(self) -> Self:
        """Build adjacency dict ignoring blocked zones and dead ends."""
        neighbors: dict[str, list[tuple[Zone, Connection]]] = {}
        start_end_names: set[str] = {
            zone.name
            for zone in self.zones
            if zone.type in (zone_types.START_ZONE, zone_types.END_ZONE)
        }

        # Add neighbors ignoring BLOCKED zones
        for conn in self.connections:
            if (
                conn.zone_a.type == zone_types.BLOCKED
                or conn.zone_b.type == zone_types.BLOCKED
            ):
                continue
            neighbors.setdefault(conn.zone_a.name, []).append(
                (conn.zone_b, conn)
            )
            neighbors.setdefault(conn.zone_b.name, []).append(
                (conn.zone_a, conn)
            )

        # Remove dead ends (zones with only 1 neighbor, except start/end)
        deadends = True
        while deadends:
            deadends = False
            for k, v in neighbors.items():
                if len(v) == 1 and k not in start_end_names:
                    neighbor_name = v[0][0].name
                    neighbors[neighbor_name] = [
                        item
                        for item in neighbors[neighbor_name]
                        if item[0].name != k
                    ]
                    del neighbors[k]
                    deadends = True
                    break

        self.neighbors = neighbors
        return self
