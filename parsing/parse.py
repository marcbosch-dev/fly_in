from pydantic import BaseModel, Field # type: ignore
from .data_models import Data_models
from models import Zone, Connection, Drone

class Parsing():
    @classmethod
    def parse(text: str) -> Data_models:
        
        pass

