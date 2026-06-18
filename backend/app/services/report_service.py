import json
from ..utils.prompt_loader import load_prompt

from ..models.multi_research import MultiResearchResponse
from ..models.verifier import VerifyAllResponse
from ..container import ai_provider

class ReportService:

    async def generate_report(
            self,
            query: str,
            research_response: MultiResearchResponse,
            verifier_response: VerifyAllResponse
    ):
        
        # load prompt
        prompt_template = load_prompt("report_prompt.md")

        report_prompt = (
            prompt_template
            .replace("__QUERY__", query)
            .replace("__RESEARCH_RESPONSE__", research_response.model_dump_json(indent = 2))
            .replace("__VERIFIER_RESPONSE__", verifier_response.model_dump_json(indent=2))
        )
        
        report = await ai_provider.generate(report_prompt)

        return report