import asyncio

from ..models.verifier import VerifierResponse, VerifyAllResponse
from ..services.verifier_service import VerifierService

class VerifierAgent:

    async def verify_all(self, research_results: list[VerifierResponse]):
        print("\nVerify all function called")

        tasks = await asyncio.gather(
            *[
                VerifierService().verify(
                    result.task,
                    result.summary
                )
                for result in research_results
            ]
        )

        return VerifyAllResponse(
            verified_result = tasks
        )