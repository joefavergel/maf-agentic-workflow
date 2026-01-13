from typing import Any

from fastapi import APIRouter


router = APIRouter()


@router.post("/submission")
async def create_document_submission(submission_input) -> dict[str, Any]:
    return {"message": "Document submission created successfully."}
