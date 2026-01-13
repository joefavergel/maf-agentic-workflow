from typing import Any

from fastapi import APIRouter

from app.workflows.agents.agent import call_agent


router = APIRouter()


@router.post("/submission")
async def create_document_submission(submission_input) -> dict[str, Any]:
    result = await call_agent("Summarize the Three Laws of Robotics")
    return {"response": result}
