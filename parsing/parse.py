from pydantic import ValidationError
from .grammar import MapGrammar
from .structure_validator import StructureValidator
from .data_compacter import MapDictBuilder
from models.map import Map
from lark.exceptions import UnexpectedCharacters, UnexpectedToken
from lark.exceptions import UnexpectedInput


class MapParser:
    """Orchestrates parsing: text -> syntax tree -> validation -> Map."""

    def __init__(self) -> None:
        self._grammar = MapGrammar()
        self._validator = StructureValidator()
        self._builder = MapDictBuilder()

    def parse(self, text: str) -> Map:
        """Parse raw map text and return a validated Map instance."""
        try:
            tree = self._grammar.parse(text)
            self._validator.validate(tree)
            data = self._builder.build(tree)
            
            drones_raw = data["drones"]
            nb_drones = len(drones_raw) if isinstance(drones_raw, list) else 0
            return Map.model_validate(data, context={"nb_drones": nb_drones})
        except (UnexpectedInput, UnexpectedToken, UnexpectedCharacters) as e:
            raise ValueError(
                f"Error in line {e.line}\n"
                f"{e}"
            )
        except ValidationError as err:
            msgs: list[str] = []
            for e in err.errors():
                loc = e["loc"]
                section = str(loc[0]) if loc else ""
                lines = self._builder.line_map.get(section)

                # Si es lista (zones/connections), saca la línea por índice; si es int (drones), úsalo directo
                if isinstance(lines, list) and len(loc) >= 2:
                    line = lines[int(loc[1])]
                elif isinstance(lines, int):
                    line = lines
                else:
                    line = "?"

                msgs.append(f"Error in line {line} ({section}): {e['msg']}")
            raise ValueError("\n".join(msgs)) from err
        
