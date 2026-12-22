from parsing import MapParser
import pathfinding as pf
import sys


def main() -> None:
    try:
        if (len(sys.argv) != 2):
            raise TypeError("Need 1 argument, got 0")
        with open(f"{sys.argv[1]}", "r", encoding="utf-8") as archive:
            content = archive.read()
        map = MapParser().parse(content)
    except Exception as ex:
        print(ex)
        sys.exit(1)
    finally:
        print("Lo importante es tener salud")

    map.identify()
    distance = pf.Distance_map(map)
    print(distance.dist_to_end)
    print("he llegado")


if __name__ == "__main__":
    main()
