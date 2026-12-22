import heapq
import models as m


class Distance_map:
    def __init__(self, map: m.Map):
        self._map = map
        self.dist_to_end: dict[str, int] = self._calculate(self._map)

    def _calculate(self, map: m.Map) -> dict[str, int]:
        """Calculate cost in turns from the actual zone to end_zone."""
        dist_to_end: dict[str, int] = {}
        heap: list[tuple[int, str]] = []

        zone_cost_turns: dict[str, int] = {
            zone.name: zone.get_turn_movement_cost
            for zone in map.zones
        }

        for zone in map.zones:
            if zone.type == m.z_types.END_ZONE:
                dist_to_end[zone.name] = 0
                heapq.heappush(heap, (0, zone.name))

        while heap:
            current_distance, current_name = heapq.heappop(heap)

            if current_distance > dist_to_end[current_name]:
                continue

            new_dist = current_distance + zone_cost_turns[current_name]

            for neighbor_zone, _ in map.neighbors.get(current_name, []):
                neighbor_name = neighbor_zone.name

                if (
                    neighbor_name not in dist_to_end
                    or new_dist < dist_to_end[neighbor_name]
                ):
                    dist_to_end[neighbor_name] = new_dist
                    heapq.heappush(heap, (new_dist, neighbor_name))

        return dist_to_end

    def get_distance(self, zone_name: str) -> int | None:
        """Return minimum turn cost from zone_name to end_zone, or None."""
        return self.dist_to_end.get(zone_name)

    def is_reachable(self, zone_name: str) -> bool:
        """Check whether a zone can reach end_zone."""
        return zone_name in self.dist_to_end
