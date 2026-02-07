"""API Gateway - Service for handling frontend requests and routing to backend services."""

from api_gateway.app import app
from api_gateway.routes import router




__all__ = [
    "app",
    "router",
    "main"
]


def main() -> None:
    """Main entry point for api-gateway service."""
    import uvicorn
    print("Starting API Gateway on http://localhost:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)
