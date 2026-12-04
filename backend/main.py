from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from rag import BoxingRAG

from backend.schemas import (
    QuestionRequest,
    QuestionResponse,
    HealthResponse
)


# --------------------------------------------------
# INITIALIZE FASTAPI
# --------------------------------------------------

app = FastAPI(
    title="BoxingIQ API",
    description=(
        "AI-Powered Boxing Intelligence "
        "& USA Boxing Rulebook Knowledge Assistant"
    ),
    version="1.0.0"
)


# --------------------------------------------------
# CORS CONFIGURATION
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# --------------------------------------------------
# INITIALIZE RAG PIPELINE
# --------------------------------------------------

rag = None


@app.on_event("startup")
def startup_event():

    global rag

    try:
        print("\nInitializing BoxingIQ Backend...")

        rag = BoxingRAG()

        print("BoxingIQ Backend Started Successfully.")

    except Exception as error:

        print(f"RAG Initialization Failed: {error}")
        raise RuntimeError(
            "Failed to initialize BoxingIQ RAG Pipeline."
        )


# --------------------------------------------------
# ROOT ENDPOINT
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "Welcome to BoxingIQ API",
        "status": "Running",
        "documentation": "/docs"
    }


# --------------------------------------------------
# HEALTH CHECK
# --------------------------------------------------

@app.get(
    "/health",
    response_model=HealthResponse
)
def health_check():

    if rag is None:

        raise HTTPException(
            status_code=503,
            detail="RAG pipeline is not initialized."
        )

    return {
        "status": "healthy",
        "message": "BoxingIQ API and RAG pipeline are running."
    }


# --------------------------------------------------
# ASK QUESTION ENDPOINT
# --------------------------------------------------

@app.post(
    "/ask",
    response_model=QuestionResponse
)
def ask_question(request: QuestionRequest):

    if rag is None:

        raise HTTPException(
            status_code=503,
            detail="RAG pipeline is not available."
        )

    try:

        result = rag.generate_answer(request.question)

        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception as error:

        print(f"Question Processing Error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Failed to generate an answer."
        )