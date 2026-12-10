from lark import Token, Tree
from models import Zone


def _extract_capacity(hub_node: Tree[Token]) -> int:
    meta_node: Tree[Token] | None = None
    for child in hub_node.children:
        if isinstance(child, Tree) and child.data == "hub_meta":
            meta_node = child
            break

    if meta_node is None:
        return 1

    for item in meta_node.children:
        if isinstance(item, Tree) and item.data == "capacity_meta":
            for leaf in item.children:
                if isinstance(leaf, Token):
                    return int(str(leaf))

    return 1


def _collect_zones(
    tree: Tree[Token],
    rule_name: str,
    zones_by_name: dict[str, Zone],
    zones_data: list[dict[str, object]],
) -> None:
    for hub_node in tree.find_data(rule_name):
        tokens = [c for c in hub_node.children if isinstance(c, Token)]
        zone_name = str(tokens[0])
        zone_dict: dict[str, object] = {
            "name": zone_name,
            "type_zone": str(hub_node.data),
            "max_capacity": _extract_capacity(hub_node),
        }
        zones_data.append(zone_dict)
        zones_by_name[zone_name] = Zone(**zone_dict)


def build_map_dict(tree: Tree[Token]) -> dict[str, object]:
    drones_node: Tree[Token] = next(tree.find_data("drones"))
    nb_token: Token = next(
        c for c in drones_node.children if isinstance(c, Token)
    )
    nb_drones = int(str(nb_token))

    drones_data: list[dict[str, int]] = [
        {"id": i} for i in range(nb_drones)
    ]

    zones_by_name: dict[str, Zone] = {}
    zones_data: list[dict[str, object]] = []

    for role_rule in ("start_hub", "hub", "end_hub"):
        _collect_zones(tree, role_rule, zones_by_name, zones_data)

    connections_data: list[dict[str, object]] = []
    for conn_node in tree.find_data("connections"):
        conn_tokens = [
            str(c) for c in conn_node.children if isinstance(c, Token)
        ]
        src_name = conn_tokens[0]
        dst_name = conn_tokens[1]
        connections_data.append(
            {
                "name": f"{src_name}-{dst_name}",
                "zone_a": zones_by_name[src_name],
                "zone_b": zones_by_name[dst_name],
            }
        )

    return {
        "drones": drones_data,
        "zones": zones_data,
        "connections": connections_data,
    }