from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.chat import router as chat_router

app = FastAPI(
    title="Customer Support RAG API",
    description="API for answering customer queries based on product documentation.",
    version="1.0.0"
)

# Configure CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], # Update if your frontend port differs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat_router, prefix="/api")

@app.get("/", tags=["Health"])
async def root():
    return {"message": "RAG Support Bot API is running. Go to /docs for Swagger UI."}

@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "healthy"}