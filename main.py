from fastapi import FastAPI
from routes.upload import router as upload_router
from routes.chat import router as chat_router
from routes.auth import router as auth_router


app = FastAPI()


app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "Enterprise Knowledge Assistant Backend Running"
    }