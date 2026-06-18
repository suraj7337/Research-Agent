from pydantic import BaseModel

class ProgressEvent(BaseModel):
    stage: str
    message: str