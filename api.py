
import os
import subprocess
import sys
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


# ==========================================
# 1. FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="Enterprise Hybrid RAG API",
    description=(
        "Enterprise document question-answering API "
        "using Vector Search, BM25, RRF and "
        "Cross-Encoder Reranking."
    ),
    version="1.0.0"
)


# ==========================================
# 2. PROJECT PATH
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

ANSWER_GENERATOR = (
    BASE_DIR
    / "src"
    / "generation"
    / "answer_generator.py"
)


# ==========================================
# 3. DOCUMENT OPTIONS
# ==========================================

SOURCE_OPTIONS = {
    "LUMS": "1",
    "Portsmouth": "2",
    "UOL": "3",
    "All": "0"
}


# ==========================================
# 4. REQUEST MODEL
# ==========================================

class QuestionRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=1,
        description="Question to ask from policy documents"
    )

    document: str = Field(
        default="All",
        description="Choose LUMS, Portsmouth, UOL or All"
    )


# ==========================================
# 5. HOME ENDPOINT
# ==========================================

@app.get("/")
def home():

    return {
        "status": "success",
        "message": "Enterprise Hybrid RAG API is running!",
        "docs": "/docs"
    }


# ==========================================
# 6. HEALTH CHECK ENDPOINT
# ==========================================

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "Enterprise Hybrid RAG API"
    }


# ==========================================
# 7. HELPER FUNCTION: EXTRACT ANSWER
# ==========================================

def extract_rag_response(output):

    answer_marker = "ENTERPRISE RAG ANSWER"
    sources_marker = "CITED SOURCES"

    # Check whether final answer exists
    if answer_marker not in output:

        raise ValueError(
            "Final RAG answer was not found in output."
        )

    # Extract answer section
    answer_section = output.split(
        answer_marker, 1
    )[1]

    # Separate answer from cited sources
    if sources_marker in answer_section:

        answer, sources_section = answer_section.split(
            sources_marker, 1
        )

    else:

        answer = answer_section
        sources_section = ""

    # Clean answer
    answer = answer.strip()

    # Remove separator lines
    answer = answer.strip("=\n ")

    # Extract cited sources
    sources = []

    for line in sources_section.splitlines():

        line = line.strip()

        if line.startswith("- Source"):

            sources.append(
                line.removeprefix("- ").strip()
            )

    return answer, sources


# ==========================================
# 8. ASK QUESTION ENDPOINT
# ==========================================

@app.post("/ask")
def ask_question(request: QuestionRequest):

    # Validate question
    question = request.question.strip()

    if not question:

        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    # Validate selected document
    if request.document not in SOURCE_OPTIONS:

        raise HTTPException(
            status_code=400,
            detail=(
                "Invalid document selection. "
                "Choose LUMS, Portsmouth, UOL or All."
            )
        )

    # Check answer generator file
    if not ANSWER_GENERATOR.exists():

        raise HTTPException(
            status_code=500,
            detail="Answer generator file not found."
        )

    # Prepare interactive input
    user_input = (
        f"{SOURCE_OPTIONS[request.document]}\n"
        f"{question}\n"
    )

    # Configure UTF-8 encoding for Windows
    env = os.environ.copy()

    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUTF8"] = "1"

    try:

        # ==================================
        # RUN HYBRID RAG PIPELINE
        # ==================================

        result = subprocess.run(

            [
                sys.executable,
                str(ANSWER_GENERATOR)
            ],

            input=user_input,

            capture_output=True,

            text=True,

            encoding="utf-8",

            errors="replace",

            env=env,

            cwd=str(BASE_DIR),

            timeout=300
        )

        # ==================================
        # HANDLE EXECUTION ERRORS
        # ==================================

        if result.returncode != 0:

            raise HTTPException(
                status_code=500,
                detail={
                    "message": "Hybrid RAG execution failed.",
                    "error": result.stderr[-3000:]
                }
            )

        # ==================================
        # EXTRACT CLEAN ANSWER AND SOURCES
        # ==================================

        try:

            answer, sources = extract_rag_response(
                result.stdout
            )

        except ValueError as error:

            raise HTTPException(
                status_code=500,
                detail=str(error)
            )

        # ==================================
        # RETURN CLEAN API RESPONSE
        # ==================================

        return {

            "status": "success",

            "question": question,

            "selected_document": request.document,

            "answer": answer,

            "sources": sources

        }

    # ======================================
    # HANDLE TIMEOUT
    # ======================================

    except subprocess.TimeoutExpired:

        raise HTTPException(
            status_code=504,
            detail="RAG processing timed out."
        )

    # ======================================
    # HANDLE HTTP ERRORS
    # ======================================

    except HTTPException:

        raise

    # ======================================
    # HANDLE OTHER ERRORS
    # ======================================

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
