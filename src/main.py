from fastapi import FastAPI
from src.config import settings
from src.routers import user

app = FastAPI(title=settings.app_name)
app.include_router(user.router)

@app.get("/health")
def health():
    return {"status": "ok"}
