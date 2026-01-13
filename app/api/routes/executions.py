from typing import Any

from fastapi import APIRouter


router = APIRouter()


@router.get("/execution")
async def get_execution(execution_id: str) -> dict[str, Any]:
    return {"message": "Execution retrieved successfully."}
