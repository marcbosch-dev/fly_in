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
    except PermissionError:
        print(f"Error: Permission denied, change permission '{sys.argv[1]}'")
        sys.exit(1)
    except Exception as ex:
        print(ex)
        sys.exit(1)

    map.identify()
    distance = pf.Distance_map(map)
    print(distance.dist_to_end)

    pathPlaner = pf.PathPlanner(map, distance.dist_to_end)
    routes: dict[int, list[tuple[str, int]]] = {}
    for drone in map.drones:
        routes[drone.id] = pathPlaner.find_drone_path()

    print("Rutas generadas")
    for drone, route in routes.items():
        print(drone, route)
    
    print("he llegado al final del main")


if __name__ == "__main__":
    main()
