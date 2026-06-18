from fastapi import APIRouter

from ..models.request import ResearchRequest
from ..models.planner import PlannerResponse
from ..services.planner_service import PlannerService

router = APIRouter()

@router.post("/plan", response_model=PlannerResponse)
async def plan(request: ResearchRequest) -> PlannerResponse:
    response = await PlannerService().plan(request.query)
    
    return PlannerResponse(tasks=response)