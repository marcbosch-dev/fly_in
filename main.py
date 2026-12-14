from parsing import Parsing as ps
import sys

if __name__ == "__main__":
    try:
        if (len(sys.argv) != 2):
            raise TypeError("Need 1 argument, got 0")
        with open(f"{sys.argv[1]}", "r", encoding="utf-8") as archive:
            content = archive.read()
        map = ps.parse(content)
        map.identify()
    except Exception as ex:
        print(ex)
        sys.exit(1)

    print("he llegado")
