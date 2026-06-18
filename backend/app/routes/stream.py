from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from ..agents.research_agent import ResearchAgent

router = APIRouter()

async def event_generator(query: str):
    async for event in(
        ResearchAgent().stream_run(query)
    ):
        yield f"data: {event}\n\n"

@router.get("/stream-agent")
async def stream_agent(query: str):

    return StreamingResponse(
        event_generator(query),
        media_type="text/event-stream"
    )


'''

POST + StreamingResponse


@router.post("/stream-agent")
async def stream_agent(
    request: ResearchRequest
):

    async def event_generator():

        async for event in ResearchAgent().stream_run(
            request.query
        ):
            yield (
                f"data: {json.dumps(event)}\n\n"
            )

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream"
    )

------------------------------------------------------
How to consume POST streams?

Not with EventSource.

Use:

fetch("/stream-agent", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        query: "Compare React Angular Vue"
    })
})

and then read the stream:

const reader = response.body.getReader();
'''