
import subprocess
import sys
from pathlib import Path


# =====================================
# 1. PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parents[1]

answer_generator = (
    BASE_DIR / "src" / "generation" / "answer_generator.py"
)


# =====================================
# 2. CHECK REQUIRED FILE
# =====================================

if not answer_generator.exists():
    raise FileNotFoundError(
        "Answer generator file not found!"
    )


# =====================================
# 3. START HYBRID RAG SYSTEM
# =====================================

print("=" * 60)
print("ENTERPRISE HYBRID RAG SYSTEM")
print("=" * 60)

print("\nStarting document retrieval and answer generation...\n")

subprocess.run(
    [sys.executable, str(answer_generator)],
    cwd=BASE_DIR,
    check=True
)

print("\nHybrid RAG execution completed.")
