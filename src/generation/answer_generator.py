
import re
import os
import sys
import importlib.util
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq


# =====================================
# 1. PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")


# =====================================
# 2. LOAD HYBRID SEARCH MODULE
# =====================================

hybrid_search_path = (
    BASE_DIR / "src" / "retrieval" / "hybrid_search.py"
)

spec = importlib.util.spec_from_file_location(
    "hybrid_search_module",
    hybrid_search_path
)

hybrid_search_module = importlib.util.module_from_spec(spec)

sys.modules[spec.name] = hybrid_search_module

spec.loader.exec_module(hybrid_search_module)

hybrid_search = hybrid_search_module.hybrid_search


# =====================================
# 3. LOAD GROQ API KEY
# =====================================

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")


# =====================================
# 4. CONNECT TO GROQ
# =====================================

client = Groq(api_key=api_key)

print("Groq API connected successfully!")


# =====================================
# 5. DOCUMENT SELECTION
# =====================================

print("\nAVAILABLE DOCUMENTS")

source_options = {
    "1": "LUMS_Leave_Policy.txt",
    "2": "Portsmouth_Information_Security_Policy.txt",
    "3": "UOL_Employee_Handbook.txt"
}

for number, filename in source_options.items():
    print(f"{number}. {filename}")

print("0. Search All Documents")

source_choice = input(
    "\nSelect document (0-3): "
).strip()

if source_choice == "0":
    source_filter = None

elif source_choice in source_options:
    source_filter = source_options[source_choice]

else:
    raise ValueError("Invalid document selection.")


# =====================================
# 6. USER QUESTION
# =====================================

question = input("\nEnter your question: ").strip()

if not question:
    raise ValueError("Please enter a valid question.")

print("\nUSER QUESTION:")
print(question)

print("\nSELECTED DOCUMENT:")
print(source_filter or "All Documents")


# =====================================
# 7. HYBRID RETRIEVAL
# =====================================

print("\nSearching relevant documents...")

retrieved_results = hybrid_search(
    query=question,
    top_k=5,
    source_filter=source_filter
)

if not retrieved_results:
    print("\nNo relevant document chunks found.")
    sys.exit(0)


# =====================================
# 8. BUILD DOCUMENT CONTEXT
# =====================================

context_parts = []

for index, result in enumerate(retrieved_results, start=1):

    chunk = result["chunk"]

    context_parts.append(
        f"""
Source {index}
Document: {chunk['source']}
Chunk ID: {chunk['chunk_id']}
Content:
{chunk['text']}
"""
    )

context = "\n\n".join(context_parts)



# =====================================
# 9. SYSTEM PROMPT
# =====================================

system_prompt = """
You are an Enterprise Document Assistant.

Your task is to answer questions using ONLY
the information provided in the document context.

STRICT RULES:

1. Never use outside knowledge.
2. Never invent facts, figures, dates, or policies.
3. Every factual statement must be supported
   by the provided context.
4. If a document mentions a topic but does not
   provide its details, clearly say that the
   details are not available in the retrieved
   document excerpts.
5. Do not fill missing information using assumptions.
6. Do not combine policies from different
   organizations as if they belong to one organization.
7. Clearly identify the organization or document
   associated with each policy.
8. Every factual statement must include a citation.
9. Use citations exactly in this format: [Source 1].
10. Only cite source numbers available in the context.
11. If the answer is not available, say so clearly.
12. Keep the answer clear, structured, and concise.
"""



# =====================================
# 10. USER PROMPT
# =====================================

user_prompt = f"""
DOCUMENT CONTEXT:

{context}

USER QUESTION:

{question}

Answer using only the document context.

Add a citation such as [Source 1] after every factual statement.
"""


# =====================================
# 11. GENERATE ANSWER
# =====================================

print("\nGenerating document-based answer...")

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ],
    temperature=0.2
)


# =====================================
# 12. DISPLAY ANSWER
# =====================================

answer = response.choices[0].message.content

print("\n" + "=" * 60)
print("ENTERPRISE RAG ANSWER")
print("=" * 60)

print(answer)


# =====================================
# 13. DISPLAY CITED SOURCES
# =====================================

print("\n" + "=" * 60)
print("CITED SOURCES")
print("=" * 60)

cited_source_numbers = set(
    int(number)
    for number in re.findall(
        r"[\[【]Source\s+(\d+)[\]】]",
        answer,
        flags=re.IGNORECASE
    )
)

if cited_source_numbers:

    for number in sorted(cited_source_numbers):

        if 1 <= number <= len(retrieved_results):

            chunk = retrieved_results[number - 1]["chunk"]

            print(
                f"- Source {number}: "
                f"{chunk['source']} "
                f"(Chunk {chunk['chunk_id']})"
            )

        else:
            print(f"- Invalid source citation: {number}")

else:
    print("No explicit source citations were returned.")
    print("Retrieved documents:")

    for result in retrieved_results:
        chunk = result["chunk"]
        print(
            f"- {chunk['source']} "
            f"(Chunk {chunk['chunk_id']})"
        )

print("=" * 60)
