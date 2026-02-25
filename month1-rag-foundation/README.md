# Month 1 RAG Foundation (Day 1)

This is your Day 1 starter project for the roadmap.

## What this includes
- Structured output schema (Pydantic)
- JSON-mode style response contract
- Validation before use
- First `ask(question)` flow using local docs as context

## Setup
```powershell
cd month1-rag-foundation
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

Set your `OPENAI_API_KEY` in `.env`.

## Run
```powershell
python app.py --question "What are the support response targets?"
```

## Next (Week 2)
- Replace local context loader with embeddings + vector DB
- Move to LangChain + pgvector retrieval pipeline
