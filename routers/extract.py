from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from services.gpt_service import extract_requirements

router = APIRouter()

@router.post("/extract")
async def extract_from_text(request: Request):
    data = await request.json()
    raw_text = data.get("text")

    if not raw_text:
        return JSONResponse(status_code=400, content={"error": "Missing 'text' in request body."})

    result = await extract_requirements(raw_text)
    return JSONResponse(content=result)