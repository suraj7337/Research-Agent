from fastapi import APIRouter

from ..models.request import ResearchRequest
from ..models.response import ResearchResponse
from ..models.multi_research import MultiResearchResponse

from ..services.research_service import ResearchService

from ..agents.researcher_agent import ResearcherAgent

router = APIRouter()

@router.post("/research", response_model=ResearchResponse)
async def research(request: ResearchRequest)-> ResearchResponse:
    # print("\nResearch API called...")
    response = await ResearchService().research(request.query)
    # print("\nResponse received : ", response)
    return {
        "query" : request.query,
        "summary" : response
        }

@router.post("/multi-step-research", response_model=MultiResearchResponse)
async def research_many(request: ResearchRequest)-> MultiResearchResponse:
    print("Multi research API called ...")
    return await ResearcherAgent().multi_step_research(request.query)
