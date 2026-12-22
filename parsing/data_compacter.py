from lark import Token, Tree
from models.zone import Zone


class MapDictBuilder:
    """Converts a validated Lark parse tree into a dict for Pydantic Map."""

    def build(self, tree: Tree[Token]) -> dict[str, object]:
        """Build the complete dictionary with drones, zones, and connections."""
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
            self._collect_zones(
                tree, role_rule, zones_by_name, zones_data, nb_drones
            )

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
                    "max_link_capacity": self._extract_link_capacity(
                        conn_node
                    ),
                }
            )

        return {
            "drones": drones_data,
            "zones": zones_data,
            "connections": connections_data,
        }

    def _collect_zones(
        self,
        tree: Tree[Token],
        role_rule: str,
        zones_by_name: dict[str, Zone],
        zones_data: list[dict[str, object]],
        nb_drones: int,
    ) -> None:
        for hub_node in tree.find_data(role_rule):
            tokens = [c for c in hub_node.children if isinstance(c, Token)]
            zone_name = str(tokens[0])
            coord = (int(str(tokens[1])), int(str(tokens[2])))
            color, zone_type, max_capacity = self._extract_hub_meta(
                hub_node, role_rule
            )

            zone_dict: dict[str, object] = {
                "name": zone_name,
                "coord": coord,
                "color": color,
                "type": zone_type,
                "max_capacity": max_capacity,
            }
            zones_data.append(zone_dict)
            zones_by_name[zone_name] = Zone.model_validate(
                zone_dict, context={"nb_drones": nb_drones}
            )

    def _extract_hub_meta(
        self,
        hub_node: Tree[Token],
        role_rule: str,
    ) -> tuple[str | None, str | None, int | None]:
        default_type: str = "normal"
        if role_rule == "start_hub":
            default_type = "start_zone"
        elif role_rule == "end_hub":
            default_type = "end_zone"

        meta_node: Tree[Token] | None = None
        for child in hub_node.children:
            if isinstance(child, Tree) and child.data == "hub_meta":
                meta_node = child
                break

        color: str | None = None
        zone_type: str = default_type
        max_capacity: int | None = 1

        if meta_node is None:
            return color, zone_type, max_capacity

        for item in meta_node.children:
            if not isinstance(item, Tree):
                continue
            token = next(
                (c for c in item.children if isinstance(c, Token)), None
            )
            if token is None:
                continue

            if item.data == "color_meta":
                color = str(token)
            elif item.data == "zone_meta":
                zone_type = str(token)
            elif item.data == "capacity_meta":
                max_capacity = int(str(token))

        return color, zone_type, max_capacity

    def _extract_link_capacity(self, conn_node: Tree[Token]) -> int | None:
        for child in conn_node.children:
            if isinstance(child, Tree) and child.data == "conn_meta":
                for item in child.children:
                    if (
                        isinstance(item, Tree)
                        and item.data == "max_link_cap_meta"
                    ):
                        token = next(
                            (c for c in item.children if isinstance(c, Token)),
                            None,
                        )
                        if token is not None:
                            return int(str(token))
        return None