from pydantic import BaseModel, Field # type: ignore
from .data_models import Data_models
from .grammar import build_parser
from .structure_validator import struct_validator
from lark import Lark

class Parsing():
    @classmethod
    def parse(cls, text: str) -> Data_models:
        parser = build_parser()
        try:
            tree = parser.parse(text)
            struct_validator(tree)
        except ValueError as ex:
            print(ex)
        # print(tree.pretty())

