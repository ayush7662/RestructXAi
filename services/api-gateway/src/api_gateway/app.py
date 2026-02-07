"""FastAPI application for API Gateway."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api_gateway.routes import router

app = FastAPI(
    title="API Gateway",
    description="API Gateway for RestructXAI - Frontend communication layer",
    version="0.1.0"
)

# Configure CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual frontend origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(router, prefix="/api", tags=["api"])


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "service": "api-gateway",
        "status": "running",
        "endpoints": {
            "health": "/api/health",
            "graph": "/api/graph",
            "generate": "/api/graph/generate",
            "nodes": "/api/graph/nodes",
            "edges": "/api/graph/edges"
        }
    }

