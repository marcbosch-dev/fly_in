import models

if __name__ == "__main__":
    print("hola putaso")
    drone = models.Drone(id=1)
    print(drone.identify())

    zone1 = models.Zone(name="Casa", type_zone="normal", max_capacity=1)
    zone2 = models.Zone(name="Sotano", type_zone="normal", max_capacity=1)
    connection = models.Connection(name="pasillo", zone_a=zone1, zone_b=zone2)
    network = models.Map(zones={zone1.name: zone1, zone2.name: zone2})
    print(zone1.identify())
    print(zone2.identify())
    print(connection.identify())
    print(network.zones.keys())
