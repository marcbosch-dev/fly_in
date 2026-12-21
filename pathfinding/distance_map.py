import heapq
import models as m


def calc_dist_to_goal(map: m.Map) -> dict[str, int]:
    """Calculate cost in turns for a drone from the actual zone to end_zone."""
    dist_to_goal: dict[str, int] = {}
    heap: list[tuple[int, str]] = []

    if map.neighbors is None:
        return {}
    zone_cost_turns: dict[str, int] = {
        zone.name: zone.get_turn_movement_cost
        for zone in map.zones
    }

    for zone in map.zones:
        if zone.type == m.z_types.END_ZONE:
            dist_to_goal[zone.name] = 0
            heapq.heappush(heap, (0, zone.name))

    while heap:
        current_distance, current_name = heapq.heappop(heap)

        if current_distance > dist_to_goal[current_name]:
            continue

        new_dist = current_distance + zone_cost_turns[current_name]

        for neighbor_zone, _ in map.neighbors.get(current_name, []):
            neighbor_name = neighbor_zone.name

            if (
                neighbor_name not in dist_to_goal
                or new_dist < dist_to_goal[neighbor_name]
            ):
                dist_to_goal[neighbor_name] = new_dist
                heapq.heappush(heap, (new_dist, neighbor_name))

    return dist_to_goal
