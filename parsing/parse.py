from .grammar import MapGrammar
from .structure_validator import StructureValidator
from .data_compacter import MapDictBuilder
from models.map import Map


class MapParser:
    """Orchestrates parsing: text -> syntax tree -> validation -> Map."""

    def __init__(self) -> None:
        self._grammar = MapGrammar()
        self._validator = StructureValidator()
        self._builder = MapDictBuilder()

    def parse(self, text: str) -> Map:
        """Parse raw map text and return a validated Map instance."""
        tree = self._grammar.parse(text)
        self._validator.validate(tree)
        data = self._builder.build(tree)

        drones_raw = data["drones"]
        nb_drones = len(drones_raw) if isinstance(drones_raw, list) else 0
        return Map.model_validate(data, context={"nb_drones": nb_drones})
