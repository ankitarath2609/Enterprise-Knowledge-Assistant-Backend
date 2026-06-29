from fastapi import APIRouter, UploadFile, File
from utils.logger import logger


router = APIRouter()


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    logger.info(f"Uploaded file: {file.filename}")

    return {
        "filename": file.filename,
        "message": "PDF uploaded successfully"
    }