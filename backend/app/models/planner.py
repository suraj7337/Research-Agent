from pydantic import BaseModel

class PlannerResponse(BaseModel):
    tasks: list[str]