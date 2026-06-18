
from ..utils.report_writer import write_report
from ..database.history_repository import HistoryRepository

from ..services.planner_service import PlannerService
from ..agents.researcher_agent import ResearcherAgent
from ..agents.verifier_agent import VerifierAgent
from ..services.report_service import ReportService

class ResearchAgent:

    async def execute(self, query: str):

        yield {
            "stage": "planning",
            "message": "Planning tasks..."
        }

        yield {
            "stage": "research",
            "message": "Researching tasks..."
        }

        research_results  = None

        async for event in ResearcherAgent().stream_multi_step_research(query):

            if event.get("type") == "result":
                research_results = event["data"]
                continue
            yield event

        yield {
            "stage": "verification",
            "message": "Verifying results..."
        }

        verified_results = await VerifierAgent().verify_all(
            research_results.results
        )

        report = await ReportService().generate_report(
            query,
            research_results,
            verified_results
        )

        report_path = str(write_report(report))
        yield {
            "stage": "completed",
            "report": report_path
        }

        HistoryRepository().save_report(
            query=query,
            report_path=report_path
        )


    async def run(self, query: str):

        final_report = None

        async for event in self.execute(query):

            if event["stage"] == "completed":
                final_report = event["report"]
        
        return final_report
    

    async def stream_run(self, query: str):

        async for event in self.execute(query):
            yield event
