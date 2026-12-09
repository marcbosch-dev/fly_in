import models
from parsing import Parsing as ps
import sys

if __name__ == "__main__":
    try:
        if (len(sys.argv) != 2):
            raise TypeError("Need 1 argument, got 0")
        with open(f"{sys.argv[1]}", "r", encoding="utf-8") as archive:
            content = archive.read()
        data_models = ps.parse(content)
        print("data models: ", data_models)
    except TypeError as ex:
        print(ex)
        sys.exit(1)
    except FileNotFoundError as ex:
        print(ex)
    
    print("he llegado")
