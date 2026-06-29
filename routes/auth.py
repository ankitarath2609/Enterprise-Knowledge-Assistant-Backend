from fastapi import APIRouter
from services.auth_service import create_token


router = APIRouter()


@router.post("/login")
def login(username: str):

    token = create_token(username)

    return {
        "access_token": token
    }