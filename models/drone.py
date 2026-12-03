from pydantic import BaseModel, Field # type: ignore  

class Drone(BaseModel):
    id: int = Field(ge=0)

    def identify(self):
        return f"ID: {self.id}"