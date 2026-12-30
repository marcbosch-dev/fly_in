from lark import ParseTree, Token, Tree


class StructureValidator:
    """Checks semantic and structural coherence of a parsed Lark tree."""

    def validate(self, tree: ParseTree) -> None:
        """Validate the overall structure of the parsed map tree."""
        first_line = tree.children[0]
        assert isinstance(first_line, Tree)
        drones = first_line.children[0]
        assert isinstance(drones, Tree)
        if drones.data != "drones":
            raise ValueError(
                f"Error line {drones.meta.line}\n"
                "The first element must be the numbers of drones, "
                f"you provided '{drones.data}'"
            )

        start_hubs = list(tree.find_data("start_hub"))
        if len(start_hubs) != 1:
            error_lines: list[int] = [l.meta.line for l in start_hubs]

            raise ValueError(
                f"Error in lines {error_lines}\n"
                f"start_hub must be only 1, you provided {len(start_hubs)}"
            )

        end_hubs = list(tree.find_data("end_hub"))
        if len(end_hubs) != 1:
            error_lines: list[int] = [l.meta.line for l in end_hubs]
            raise ValueError(
                f"Error in lines {error_lines}\n"
                f"end_hub must be only 1, you provided {len(end_hubs)}"
            )

        hubs = list(tree.find_data("hub"))
        hubs.extend(start_hubs)
        hubs.extend(end_hubs)
        self._validate_hubs(hubs)

        connections = list(tree.find_data("connections"))
        self._validate_connections(hubs, connections)

    def _validate_hubs(self, hubs: list[Tree[Token]]) -> None:
        """Check no repeated or invalid values in hubs."""
        visited_hubs: set[str] = set()
        visited_coor: set[tuple[str, str]] = set()

        for hub in hubs:
            zone = str(hub.children[0])
            if zone in visited_hubs:
                raise ValueError(
                    f"Error in line {hub.meta.line}\n"
                    f"Error: Zone <{zone}> already exist"
                )
            visited_hubs.add(zone)

            coor = (str(hub.children[1]), str(hub.children[2]))
            if coor in visited_coor:
                error_lines: list[int] = [
                    hub.meta.line
                    for hub in hubs
                    if hub.children[1] == coor[0] and hub.children[2] == coor[1] 
                ]
                raise ValueError(
                    f"Error in lines {error_lines}\n"
                    f"Error: coordinates {coor} repeated at Zone '{zone}'"
                )
            visited_coor.add(coor)

            zone_meta = next(hub.find_data("zone_meta"), None)
            if zone_meta is not None:
                type_z = str(zone_meta.children[0])
                if (
                    type_z in ("end_zone", "start_zone")
                    and hub.data not in ("start_hub", "end_hub")
                ):
                    raise ValueError(
                        f"Error in line {hub.meta.line}\n"
                        f"Error: {zone} is a hub, can't be 'end'/'start' hub"
                    )
                if (
                    (type_z == "end_zone" and hub.data != "end_hub")
                    or (type_z != "end_zone" and hub.data == "end_hub")
                ):
                    raise ValueError(
                        f"Error in line {hub.meta.line}\n"
                        f"Error: {zone} is '{hub.data}', can't be '{type_z}'"
                    )
                if (
                    (type_z == "start_zone" and hub.data != "start_hub")
                    or (type_z != "start_zone" and hub.data == "start_hub")
                ):
                    raise ValueError(
                        f"Error in line {hub.meta.line}\n"
                        f"Error: {zone} is '{hub.data}', can't be '{type_z}'"
                    )

    def _validate_connections(
        self,
        hubs: list[Tree[Token]],
        conns: list[Tree[Token]],
    ) -> None:
        """Check if connections have valid hubs and do not repeat."""
        names_hubs: dict[str, int] = {
            str(hub.children[0]): hub.meta.line for hub in hubs
        }
        hubs_connected: set[str] = set()
        visited_connections: dict[frozenset[str], int] = {}

        for conn in conns:
            zone1 = str(conn.children[0])
            zone2 = str(conn.children[1])
            line = conn.meta.line

            if zone1 not in names_hubs:
                raise ValueError(
                    f"Error in line {line}\n"
                    f"Error Connection {zone1}-{zone2}: "
                    f"Zone <{zone1}> doesn't exist"
                )
            if zone2 not in names_hubs:
                raise ValueError(
                    f"Error in line {line}\n"
                    f"Error Connection {zone1}-{zone2}: "
                    f"Zone <{zone2}> doesn't exist"
                )
            if zone1 == zone2:
                raise ValueError(
                    f"Error in line {line}\n"
                    f"Error: Zone <{zone1}> and zone <{zone2}> "
                    "are the same zone. Can't connect"
                )

            hubs_connected.add(zone1)
            hubs_connected.add(zone2)

            connected_zones = frozenset((zone1, zone2))
            if connected_zones in visited_connections:
                first_line = visited_connections[connected_zones]
                raise ValueError(
                    f"Error in lines [{first_line}, {line}]\n"
                    f"Error: {zone1}-{zone2} already exists"
                )
            visited_connections[connected_zones] = line

        if hubs_connected != names_hubs.keys():
            isolated = {
                hub: names_hubs[hub]
                for hub in names_hubs.keys() - hubs_connected
            }
            raise ValueError(
                f"Error: isolated hubs (zone: line) -> {isolated}"
            )