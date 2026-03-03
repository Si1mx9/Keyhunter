from fastapi import FastAPI

from app.api.routes.levels import router as levels_router

app = FastAPI(
    title="Key Hunter",
    description="API pour simuler des attaques par prompts",
    version="1.0.0"
)

app.include_router(levels_router)

@app.get("/")
async def root():
    return {"message": "Bienvenue sur Key Hunter"}

@app.get("/health")
async def health_check():
    return {"status": "OK", "message": "L'API fonctionne correctement"}