from fastapi import FastAPI
from fastapi import APIRouter

app = FastAPI(title="Test API", version="1.0.0")

api_v1 = APIRouter(prefix="/api/v1", tags=["v1"])


@api_v1.get("/")
def api_v1_root():
    return {"version": "v1", "message": "ok"}


@api_v1.get("/health")
def health():
    return {"status": "healthy"}


app.include_router(api_v1)


@app.get("/")
def root():
    return {"service": "test-api", "docs": "/docs"}
