from lark import Lark

grammar = r"""
   start: line+

   line: drones | hub 

   drones: "nb_drones" ":" NUMBER
   hub: "hub" ":" NAME NUMBER NUMBER ("[" HUB_METADATA "]")?
   
   HUB_METADATA: ZONE | COLOR | CAPACITY
   ZONE: "zone=" NAME
   COLOR: "color=" NAME
   CAPACITY: "max_drones=" NUMBER
   NAME: /[a-zA-Z]+/
   NUMBER: /[0-9]+/

   %import common.WS
   %ignore WS 
"""

parser = Lark(grammar, parser="lalr")
tree = parser.parse(
    """
    nb_drones: 4
    hub: root 10 10 [max_drones=2]
    """
)
print(tree.pretty())