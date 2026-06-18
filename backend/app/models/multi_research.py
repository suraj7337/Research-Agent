from pydantic import BaseModel

class TaskResult(BaseModel):
    task: str
    summary: str

class MultiResearchResponse(BaseModel):
    results: list[TaskResult]