from typing import Any
from lark import Lark, Tree


class MapGrammar:
    """Holds the Lark grammar definition and parses raw text into a Tree."""

    GRAMMAR: str = r"""
        start: line+

        line: drones
            | hub
            | start_hub
            | end_hub
            | connections

        drones: "nb_drones" ":" NUMBER
        hub: "hub" ":" NAME NUMBER NUMBER hub_meta?
        start_hub: "start_hub" ":" NAME NUMBER NUMBER hub_meta?
        end_hub: "end_hub" ":" NAME NUMBER NUMBER hub_meta?
        connections: "connection" ":" NAME "-" NAME conn_meta?

        hub_meta: "[" (zone_meta | color_meta | capacity_meta)+ "]"
        conn_meta: "[" max_link_cap_meta "]"

        zone_meta: "zone=" NAME
        color_meta: "color=" NAME
        capacity_meta: "max_drones=" NUMBER
        max_link_cap_meta: "max_link_capacity=" NUMBER

        NAME: /[A-Za-z0-9_]+/
        NUMBER: /[-+]?[0-9]+/
        COMMENT: /#[^\r\n]*/

        %ignore COMMENT
        %import common.WS
        %ignore WS
    """

    def __init__(self) -> None:
        self._parser: Lark = Lark(self.GRAMMAR, propagate_positions=True)

    def parse(self, text: str) -> Tree[Any]:
        """Parse raw map text and return the Lark syntax tree."""
        return self._parser.parse(text)
