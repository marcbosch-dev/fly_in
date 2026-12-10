from pydantic import BaseModel, Field # type: ignore
from .grammar import build_parser
from .structure_validator import struct_validator
from .data_compacter import build_map_dict
from models.map import Map
from lark import Lark

class Parsing() :
    @classmethod
    def parse(cls, text: str) -> Map:
        map: Map
        parser = build_parser()
        try:
            tree = parser.parse(text)
            struct_validator(tree)
            data = build_map_dict(tree)
            print(data)
        except Exception as ex:
            print(ex)
        # print(tree.pretty())

