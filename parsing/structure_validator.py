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
                raise ValueError(f"Error: Zone <{zone}> already exist")
            visited_hubs.add(zone)

            coor = (str(hub.children[1]), str(hub.children[2]))
            if coor in visited_coor:
                raise ValueError(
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
                        f"Error: {zone} is a hub, can't be 'end' or 'start' hub"
                    )
                if (
                    (type_z == "end_zone" and hub.data != "end_hub")
                    or (type_z != "end_zone" and hub.data == "end_hub")
                ):
                    raise ValueError(
                        f"Error: {zone} is '{hub.data}', can't be '{type_z}'"
                    )
                if (
                    (type_z == "start_zone" and hub.data != "start_hub")
                    or (type_z != "start_zone" and hub.data == "start_hub")
                ):
                    raise ValueError(
                        f"Error: {zone} is '{hub.data}', can't be '{type_z}'"
                    )

    def _validate_connections(
        self,
        hubs: list[Tree[Token]],
        conns: list[Tree[Token]],
    ) -> None:
        """Check if connections have valid hubs and do not repeat."""
        names_hubs: set[str] = {str(hub.children[0]) for hub in hubs}
        hubs_connected: set[str] = set()
        visited_connections: set[frozenset[str]] = set()

        for conn in conns:
            zone1 = str(conn.children[0])
            zone2 = str(conn.children[1])
            if zone1 not in names_hubs:
                raise ValueError(
                    f"Error Connection {zone1}-{zone2}: "
                    f"Zone <{zone1}> doesn't exist"
                )
            if zone2 not in names_hubs:
                raise ValueError(
                    f"Error Connection {zone1}-{zone2}: "
                    f"Zone <{zone2}> doesn't exist"
                )
            if zone1 == zone2:
                raise ValueError(
                    f"Error: Zone <{zone1}> and zone <{zone2}> "
                    "are the same zone. Can't connect"
                )

            hubs_connected.add(zone1)
            hubs_connected.add(zone2)

            connected_zones = frozenset((zone1, zone2))
            if connected_zones in visited_connections:
                r1, r2 = connected_zones
                raise ValueError(f"Error: {r1}-{r2} already exist")
            visited_connections.add(connected_zones)

        if hubs_connected != names_hubs:
            isolated_hubs = hubs_connected ^ names_hubs
            raise ValueError(
                f"Error: {isolated_hubs} is not connected to any connection"
            )