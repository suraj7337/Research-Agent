from pydantic import BaseModel

class ResearchResponse(BaseModel):
    query: str
    summary: str