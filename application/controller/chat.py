import json
from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from application.logic.chat.api_impl import ApiImpl
from dao.session_dao import SessionDAO
from entity.param import CompletionsParam
from entity.response import SessionSummaryResponse


def build_chat_router(dao: SessionDAO) -> APIRouter:
    router = APIRouter()
    chat_api = ApiImpl(dao)

    @router.post("/v1/chat/completions")
    async def completions(req: CompletionsParam) -> StreamingResponse:
        events = chat_api.completions(req)

        def event_stream():
            for event in events:
                payload = json.dumps(event.to_dict(), ensure_ascii=False)
                yield f"data: {payload}\n\n"
            yield "event: done\ndata: {\"status\":\"completed\"}\n\n"

        return StreamingResponse(event_stream(), media_type="text/event-stream")

    @router.get("/v1/sessions/{session_id}/summary", response_model=SessionSummaryResponse)
    async def get_summary(session_id: str) -> SessionSummaryResponse:
        progress = chat_api.summary(session_id)
        return SessionSummaryResponse(**progress.__dict__)

    return router
