from pydantic import BaseModel, Field


class Drone(BaseModel):
    id: int = Field(ge=0)

    def identify(self) -> str:
        return f"ID: {self.id}"
