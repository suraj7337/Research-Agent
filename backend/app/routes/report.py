from fastapi import APIRouter

from ..utils.report_writer import write_report
from ..database.history_repository import HistoryRepository

from ..models.report import ReportRequest, ReportResponse
from ..services.report_service import ReportService

router = APIRouter()

@router.post("/generate-report", response_model= ReportResponse)
async def generate_report(request: ReportRequest)-> ReportResponse:
    response = await ReportService().generate_report(
        query=request.query,
        research_response=request.research_response,
        verifier_response=request.verifier_response
    )

    report_path = str(write_report(response))
    HistoryRepository().save_report(
        query=request.query,
        report_path=report_path
    )

    return ReportResponse(
        report = report_path
    )