from lark import Lark

GRAMMAR = r"""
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


def build_parser() -> Lark:
    """Create a parser of Lark to evaluate the text."""
    return Lark(GRAMMAR)


if __name__ == "__main__":
    parser = Lark(GRAMMAR, parser="lalr")
    tree = parser.parse(
        """
        nb_drones: 4
        hub: rootAAA_2 10 10 [max_drones=2]
        # comentario aleatorio
        start_hub: sotano 10 10 [color=hola zone=manuel]
        connection: sotano-casa [max_link_capacity=2]
        """
        )
    print(tree.pretty())
