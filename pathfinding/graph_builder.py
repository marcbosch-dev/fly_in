import models as m


def conect_neighbors(map: m.Map) -> dict[str, list[tuple[m.Zone, m.conn]]]:
    """Make a dict with all the neighbors for each Zone"""
    neighbors: dict[str, list[tuple[m.Zone, m.conn]]] = {}
    start_end_names: list[str] = []

    for n in map.zones:
        if n.type in m.z_types.START_ZONE or n.type in m.z_types.END_ZONE:
            start_end_names.append(n.name)

    # add neighbors to each zone ignoring BLOCKED areas
    for conn in map.connections:
        if (
            conn.zone_a.type in m.z_types.BLOCKED
            or conn.zone_b.type in m.z_types.BLOCKED
        ):
            continue
        neighbors.setdefault(conn.zone_a.name, []).append((conn.zone_b, conn))
        neighbors.setdefault(conn.zone_b.name, []).append((conn.zone_a, conn))

    # delete zones with only 1 neighbor [dead ends]
    deadends: bool = True
    while deadends:
        deadends = False
        for k, v in neighbors.items():
            if len(v) == 1 and k not in start_end_names:
                # Delete de conneccion betwen aviable zone and dead end zone
                neigbor_name = v[0][0].name
                for name in neighbors[neigbor_name]:
                    if name[0].name == k:
                        neighbors[neigbor_name].remove(name)
                # Delete dead end zone
                del neighbors[k]
                deadends = True
                break

    return neighbors


def graph_builder(map: m.Map) -> None:
    map.neighbors = conect_neighbors(map)

    map.identify()
