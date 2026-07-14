"""Main FastAPI Application"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.config import get_settings

# Import routes (will be created)
# from app.routes import auth, competitors, posts, generation

app = FastAPI(
    title="LinkedIn Competitor Analysis MCP Server",
    description="AI-powered tool to analyze competitor LinkedIn posts and generate original content",
    version="0.1.0",
)

settings = get_settings()

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint"""
    return JSONResponse(
        {
            "message": "LinkedIn Competitor Analysis MCP Server",
            "version": "0.1.0",
            "docs": "/docs",
            "status": "operational",
        }
    )


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return JSONResponse(
        {
            "status": "healthy",
            "service": "linkedin-mcp-server",
        }
    )


# Include routes (uncomment as they're created)
# app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
# app.include_router(competitors.router, prefix="/competitors", tags=["Competitors"])
# app.include_router(posts.router, prefix="/posts", tags=["Posts"])
# app.include_router(generation.router, prefix="/generate", tags=["Generation"])


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app,
        host=settings.server_host,
        port=settings.server_port,
        reload=settings.debug,
    )
