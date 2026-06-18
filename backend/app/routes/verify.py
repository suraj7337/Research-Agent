from fastapi import APIRouter

from ..models.verifier import VerifierResponse, VerificationResult,VerifyAllRequest, VerifyAllResponse
from ..services.verifier_service import VerifierService
from ..agents.verifier_agent import VerifierAgent

router = APIRouter()

@router.post("/verify-one", response_model=VerificationResult)
async def verify(request: VerifierResponse)-> VerificationResult:
    res = await VerifierService().verify(request.task, request.summary)
    return res

@router.post("/verify-many", response_model= VerifyAllResponse)
async def verify(request: VerifyAllRequest) -> VerifyAllResponse:
    res = await VerifierAgent().verify_all(request.results)
    return res