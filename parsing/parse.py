from .grammar import build_parser
from .structure_validator import struct_validator
from .data_compacter import build_map_dict
from models.map import Map


class Parsing():
    @classmethod
    def parse(cls, text: str) -> Map:
        map: Map
        parser = build_parser()
        tree = parser.parse(text)
        struct_validator(tree)
        data = build_map_dict(tree)
        drones_raw = data["drones"]
        nb_drones = len(drones_raw) if isinstance(drones_raw, list) else 0
        map = Map.model_validate(data, context={"nb_drones": nb_drones})
        return map
