from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.ontology import router as ontology_router


app = FastAPI(
    title="Ontology Portal API",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)


app.include_router(ontology_router)


@app.get("/health", tags=["Health"])
def health():
    return {"status": "UP"}