import json
from ..utils.prompt_loader import load_prompt

from ..models.verifier import VerificationData, VerificationResult
from ..container import ai_provider

class VerifierService:

    async def verify(self, task:str, summary:str) -> VerificationResult:

        # load verifier_prompt.md
        prompt_template = load_prompt("verifier_prompt.md")

        # build prompt
        verifier_prompt = (
            prompt_template
            .replace("__TASK__", task)
            .replace("__SUMMARY__", summary)
        )

        # call llm.generate()
        result = await ai_provider.generate(verifier_prompt)
        result = result.replace("```json", "").replace("```", "").strip()
        
        verification_data = json.loads(result)
        # print("\nverification_data : \n")
        # print(repr(result))
        return VerificationResult(
            task = task,
            summary = summary,
            verification= VerificationData(
                score = verification_data["Quality Score"],
                issues =(
                    verification_data["Missing Information"]
                    + verification_data["Potential Issues"]
                ),
                improved_summary = verification_data["Improved Summary"]
            )
        )
        