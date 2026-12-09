from lark import ParseTree

def struct_validator(tree: ParseTree):
    """Check if the parserTree are in the right structure"""

    drones = tree.children[0].children[0]
    if drones.data != "drones":
        raise ValueError(
            f"The first element must be the numbers of drones, you provided '{drones.data}'"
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

    connections = list(tree.find_data("connections"))

    # Que el NAME de connection exista en alguno de hubs
    # Que no se dupliquen connections o hubs o que sea en el mismo hub
    # Todo lo referente a metadatos