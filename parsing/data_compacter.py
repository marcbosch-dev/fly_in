from lark import Token, Tree
from pydantic import ValidationError
from models.zone import Zone


class MapDictBuilder:
    """Converts a validated Lark parse tree into a dict for Pydantic Map."""

    def __init__(self) -> None:
        """Initialize the builder and its source line mapping."""
        # Stores exact source line numbers for reporting Pydantic errors
        self.line_map: dict[str, object] = {
            "drones": 0,
            "zones": [],
            "connections": [],
        }

    def build(self, tree: Tree[Token]) -> dict[str, object]:
        """Build the complete dictionary with drones, zones, and connections.

        Args:
            tree: Validated Lark parse tree with propagated positions.

        Returns:
            Dictionary ready to be validated by the Pydantic Map model.
        """
        drones_node: Tree[Token] = next(tree.find_data("drones"))
        nb_token: Token = next(
            c for c in drones_node.children if isinstance(c, Token)
        )
        nb_drones = int(str(nb_token))
        self.line_map["drones"] = drones_node.meta.line

        drones_data: list[dict[str, int]] = [
            {"id": i} for i in range(nb_drones)
        ]

        zones_by_name: dict[str, Zone] = {}
        zones_data: list[dict[str, object]] = []
        zone_lines: list[int] = []

        for role_rule in ("start_hub", "hub", "end_hub"):
            self._collect_zones(
                tree,
                role_rule,
                zones_by_name,
                zones_data,
                zone_lines,
                nb_drones,
            )

        connections_data: list[dict[str, object]] = []
        conn_lines: list[int] = []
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
            conn_lines.append(conn_node.meta.line)

        self.line_map["zones"] = zone_lines
        self.line_map["connections"] = conn_lines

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
        zone_lines: list[int],
        nb_drones: int,
    ) -> None:
        """Collect and validate all zones matching a given role rule.

        Args:
            tree: Validated Lark parse tree.
            role_rule: Grammar rule name ('start_hub', 'hub', or 'end_hub').
            zones_by_name: Mapping of zone names to validated Zone instances.
            zones_data: List of raw zone dictionaries to populate.
            zone_lines: Parallel list recording each zone's source line number.
            nb_drones: Total number of drones for Pydantic validation context.

        Raises:
            ValueError: If Pydantic validation fails for any zone, including
                its source line number and failing field.
        """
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
            zone_lines.append(hub_node.meta.line)

            # Catch Pydantic validation errors for each individual Zone
            try:
                zones_by_name[zone_name] = Zone.model_validate(
                    zone_dict, context={"nb_drones": nb_drones}
                )
            except ValidationError as err:
                msgs = [
                    f"Error in line {hub_node.meta.line} "
                    f"(Zone '{zone_name}', field "
                    f"'{'.'.join(str(x) for x in e['loc'])}'): {e['msg']}"
                    for e in err.errors()
                ]
                raise ValueError("\n".join(msgs)) from err

    def _extract_hub_meta(
        self,
        hub_node: Tree[Token],
        role_rule: str,
    ) -> tuple[str | None, str | None, int | None]:
        """Extract optional metadata attributes from a hub node.

        Args:
            hub_node: Lark Tree node representing a hub definition.
            role_rule: Grammar rule name used to determine the default type.

        Returns:
            A tuple of (color, zone_type, max_capacity).
        """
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
        """Extract the optional max_link_capacity from a connection node.

        Args:
            conn_node: Lark Tree node representing a connection definition.

        Returns:
            The link capacity integer if specified, otherwise None.
        """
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