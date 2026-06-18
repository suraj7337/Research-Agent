from ..utils.prompt_loader import load_prompt

from ..container import ai_provider

class PlannerService:

    async def plan(self, query: str) -> list:
        # load planner prompt
        prompt_template = load_prompt("planner_prompt.md")

        # build prompt
        planner_prompt = (
            prompt_template
            .replace("__QUERY__", query)
        )

        result = await ai_provider.generate(planner_prompt)
        task_list = [
            task.strip()
            for task in result.split("\n")
            if task.strip()
        ]
        return task_list