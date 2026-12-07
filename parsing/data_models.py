from pydantic import BaseModel, Field # type: ignore
from models import Drone, Connection, Zone

class Data_models(BaseModel):
    nb_drones: int
    start_hub: Zone
    end_hub: Zone
    hubs: list[Zone]
    connections: list[Connection]