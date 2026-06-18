import asyncio

from ..models.multi_research import MultiResearchResponse, TaskResult
from ..services.planner_service import PlannerService
from ..services.research_service import ResearchService

async def research_task(task):
        summary = await ResearchService().research(task)
        return {
            "task": task,
            "summary": summary
        }

class ResearcherAgent:

    async def execute(self, query: str):

        task_list = await PlannerService().plan(query)

        for task in task_list:
            yield {
                "stage": "research",
                "message": f"Researching : {task}"
            }
        
        tasks = [
            asyncio.create_task(
                research_task(task)
            )
            for task in task_list
        ]

        results = []
        for completed in asyncio.as_completed(tasks):

            result = await completed

            yield{
                "stage": "research_complete",
                "message": f"{result['task']} : completed..."
            }

            results.append(result)

        response = MultiResearchResponse(
            results=[
                TaskResult(
                    task=result["task"],
                    summary=result["summary"]
                )
                for result in results
            ]
        )

        yield {
            "type": "result",
            "data": response
        }
    
    async def multi_step_research(self, query: str):

        final_result = None

        async for event in self.execute(query):

            if event.get("type") == "result":
                final_result = event["data"]
        
        return final_result
    
    async def stream_multi_step_research(
            self,
            query: str
    ):
        async for event in self.execute(query):
            yield event
