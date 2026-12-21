import models as m


def calc_dist_to_goal(map: m.Map) -> dict[str, int]:
    """Calculate cost in turns for a drone from the actuall zone to end_zone"""
    distance: int = 0
    dist_to_goal: dict[str, int] = {}

    # end hub as a heap
    for zone in map.zones:
        if zone.type == m.z_types.END_ZONE:
            dist_to_goal[zone.name] = 0
            distance += zone.get_turn_movement_cost

    
    print(*(f"{k}:{v}" for k, v in dist_to_goal.items()), sep="\n")
