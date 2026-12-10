from lark import ParseTree


def compact_information(tree: ParseTree) -> dict[str,object]:
    drones_node = next(tree.find_data("drones"))
    drones = str(drones_node.data)
    nb_drones = str(drones_node.children[0])
    
    dictionary: dict[str,object] = {
        drones: nb_drones
    }
    print("diccionario: ",dictionary)