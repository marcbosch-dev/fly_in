from lark import ParseTree, Tree, Token


def hubs_validator(hubs: list[Tree[Token]]) -> None:
    """Check if there is no repetead names in hubs and Metadata is correct"""
    visited_hubs: set[str] = set()

    for hub in hubs:
        zone = str(hub.children[0])
        if zone in visited_hubs:
            raise ValueError(
                f"Error: Zone <{zone}> already exist"
            )
        visited_hubs.add(zone)


def conn_validator(hubs: list[Tree[Token]], conns: list[Tree[Token]]) -> None:
    """Check if the connectios have valids hubs
    and do not repeat connections"""
    names_hubs: set[str] = {str(hub.children[0]) for hub in hubs}
    visited_connections: set[frozenset[str]] = set()

    # Check if all the hubs names in connections are in names_hubs list
    # or if it doesn't repeat itself
    for conn in conns:
        zone1 = str(conn.children[0])
        zone2 = str(conn.children[1])
        if zone1 not in names_hubs:
            raise ValueError(
                f"Error: Zone <{conn.children[0]}> doesn't exist"
            )
        if zone2 not in names_hubs:
            raise ValueError(
                f"Error: Zone <{conn.children[1]}> doesn't exist"
            )
        if zone1 == zone2:
            raise ValueError(
                f"Error: Zone <{zone1}> and zone <{zone2}> "
                "are the same zone. Can't connect"
            )

        connected_zones = frozenset((zone1, zone2))
        if connected_zones in visited_connections:
            r1, r2 = connected_zones
            raise ValueError(
                f"Error: {r1}-{r2} already exist"
            )

        visited_connections.add(connected_zones)


def struct_validator(tree: ParseTree) -> None:
    """Check if the parserTree are in the right structure"""

    first_line = tree.children[0]
    assert isinstance(first_line, Tree)
    drones = first_line.children[0]
    assert isinstance(drones, Tree)
    if drones.data != "drones":
        raise ValueError(
            "The first element must be the numbers of drones, "
            f"you provided '{drones.data}'"
        )

    start_hubs = list(tree.find_data("start_hub"))
    if len(start_hubs) != 1:
        raise ValueError(
            f"start_hub must be only 1, you provided {len(start_hubs)}"
        )

    end_hubs = list(tree.find_data("end_hub"))
    if len(end_hubs) != 1:
        raise ValueError(
            f"end_hub must be only 1, you provided {len(end_hubs)}"
        )

    hubs = list(tree.find_data("hub"))
    hubs.extend(start_hubs)
    hubs.extend(end_hubs)
    hubs_validator(hubs)

    connections = list(tree.find_data("connections"))
    conn_validator(hubs, connections)
