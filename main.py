try:
    from parsing import MapParser
    import pathfinding as pf
    import sys
except KeyboardInterrupt:
    print("\nExecution interrupted by user.")
    raise SystemExit(130)


def main() -> None:
    try:
        # Opening File
        if (len(sys.argv) != 2):
            raise TypeError("Argument Error: Need 1 argument, got 0")

        with open(f"{sys.argv[1]}", "r", encoding="utf-8") as archive:
            content = archive.read()

        # Parsing and creating objects
        map = MapParser().parse(content)
        distance = pf.Distance_map(map)

        # Creating Path for all drones
        pathPlaner = pf.PathPlanner(map, distance.dist_to_end)
        routes: dict[int, list[tuple[str, int]]] = {}

        map.identify()
        for drone in map.drones:
            routes[drone.id] = pathPlaner.find_drone_path()
        for id, r in routes.items():
            print(id, r)
            print()

    except PermissionError:
        print(f"Error: Permission denied, change permission '{sys.argv[1]}'")
        sys.exit(1)
    except Exception as ex:
        print(ex)
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExecution interrupted by user.")
        raise SystemExit(130)
