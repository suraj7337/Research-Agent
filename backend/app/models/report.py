from pydantic import BaseModel

from ..models.multi_research import MultiResearchResponse
from ..models.verifier import VerifyAllResponse

class ReportRequest(BaseModel):
    query: str
    research_response: MultiResearchResponse
    verifier_response: VerifyAllResponse

class ReportResponse(BaseModel):
    report: str