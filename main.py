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
    print(pf.calc_dist_to_goal(map))
    print("he llegado")


if __name__ == "__main__":
    main()
