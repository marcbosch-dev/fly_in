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
# Errores de Parseo:
# no maneja hubs que no se conectan
# no maneja mismas coordenadas en distintos hubs
# metadatos no manejados
## type admite cualquier tipo del enum, incluso repetidos como start o end
# no tiene default=normal en caso de no indicar
# color admite cualquier texto, solo debe aceptar los colores validos e indicarlo
# revisar max_drones en zone por si hay que controlar algo 