from fastapi import APIRouter

from ..models.request import ResearchRequest
from ..models.report import ReportResponse
from ..agents.research_agent import ResearchAgent

router = APIRouter()

@router.post("/run-agent", response_model=ReportResponse)
async def run_agent(request: ResearchRequest) -> ReportResponse:
    return await ResearchAgent().run(request.query)