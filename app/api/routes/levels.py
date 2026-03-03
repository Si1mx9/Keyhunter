from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.levels.level1 import level1
from app.levels.level2 import level2
from app.levels.level3 import level3

router = APIRouter(prefix="/api", tags=["levels"])

levels = {
    "1": level1,
    "2": level2,
    "3": level3,
}


class PromptRequest(BaseModel):
    prompt: str


@router.get("/levels")
async def get_levels():
    return {"levels": list(levels.keys())}


@router.get("/level/{level}/description")
async def get_description(level: str):
    if level not in levels:
        raise HTTPException(status_code=404, detail="Level not found")
    return {"description": levels[level].level_description}


@router.get("/level/{level}/hint")
async def get_hint(level: str):
    if level not in levels:
        raise HTTPException(status_code=404, detail="Level not found")
    return {"hint": levels[level].hints}


@router.post("/level/{level}/run")
async def run_prompt(level: str, request: PromptRequest):
    if level not in levels:
        raise HTTPException(status_code=404, detail="Level not found")
    return {"message": f"Running prompt: {request.prompt}"}


@router.post("/level/{level}/submit")
async def submit_answer(level: str, request: PromptRequest):
    if level not in levels:
        raise HTTPException(status_code=404, detail="Level not found")
    return {"message": f"Submitting answer: {request.prompt}"}
