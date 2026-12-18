import models as m

def conect_neighbors(map: m.Map) -> dict[str, list[tuple[m.Zone, m.Connection]]]:
    neighbors: dict[str, list[tuple[m.Zone, m.Connection]]] = {}
    for conn in map.connections:
        if conn.zone_a.type in m.zone_types.BLOCKED or conn.zone_b.type in m.zone_types.BLOCKED:
            continue
        neighbors.setdefault(conn.zone_a.name, []).append((conn.zone_b, conn))
        neighbors.setdefault(conn.zone_b.name, []).append((conn.zone_a, conn))
    return neighbors

def graph_builder(map: m.Map) -> None:
    map.neighbors = conect_neighbors(map)

    map.identify()

