from pydantic import BaseModel

class VerifierResponse(BaseModel):
    task : str
    summary: str

class VerificationData(BaseModel):
    score: int
    issues: list[str]
    improved_summary: str

class VerificationResult(BaseModel):
    task: str
    summary: str
    verification: VerificationData


class VerifyAllRequest(BaseModel):
    results: list[VerifierResponse]

class VerifyAllResponse(BaseModel):
    verified_result : list[VerificationResult]