from fastapi import APIRouter
from utils.logger import logger


router = APIRouter()


@router.post("/chat")
def chat(query: str):

    logger.info(f"User query: {query}")

    return {
        "question": query,
        "answer": "This is a test response from backend"
    }