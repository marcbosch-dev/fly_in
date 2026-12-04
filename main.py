import models
import sys

if __name__ == "__main__":
    try:
        if (len(sys.argv) != 2):
            raise TypeError("Need 1 argument, got 0")
    except TypeError as ex:
        print(ex)
        sys.exit(1)
    print("he llegado")
