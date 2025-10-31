from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse
import os

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    contents = await file.read()
    filename = file.filename
    save_path = f"temp/{filename}"

    os.makedirs("temp", exist_ok=True)
    with open(save_path, "wb") as f:
        f.write(contents)

    return JSONResponse(content={"filename": filename, "message": "File uploaded successfully."})