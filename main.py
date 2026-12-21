from parsing import Parsing as ps
import pathfinding as pf
import sys


def main() -> None:
    try:
        if (len(sys.argv) != 2):
            raise TypeError("Need 1 argument, got 0")
        with open(f"{sys.argv[1]}", "r", encoding="utf-8") as archive:
            content = archive.read()
        map = ps.parse(content)
    except Exception as ex:
        print(ex)
        sys.exit(1)
    finally:
        print("Lo importante es tener salud")

    map.neighbors = pf.graph_builder(map)
    map.identify()
    pf.calc_dist_to_goal(map)
    print("he llegado")


if __name__ == "__main__":
    main()
# Pasos siguientes:
## cambiar el tipo compuesto para almacenar las zonas, debe ser un diccionario o algo parecido para que se pueda 'consultar a los vecinos' (debatiendolo con la IA)
## Revision de los datos ya por Pydantic, revisar que todos los datos sean validos con Field o model_validator
## Hacer el README.md
## Investigar sobre unit test