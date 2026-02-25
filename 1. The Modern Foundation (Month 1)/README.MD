# Month 1: The Modern Foundation

## Start Here
This month is about mastering AI **brain + memory** systems you can ship:
- Brain: structured outputs and function calling
- Memory: RAG with retrieval quality and context strategy

## Outcome by End of Month
You will ship one working mini-project that:
- Uses structured outputs (JSON) reliably
- Uses at least one tool/function call from the model
- Uses a production-style RAG pipeline (chunking + retrieval + reranking)
- Handles context limits intentionally

## Weekly Plan

### Week 1: LLM Fluency Core
Goal: Make model output predictable and code-friendly.
- Learn and implement:
  - JSON/structured output responses
  - Function calling (tool invocation)
  - Basic retries/validation when outputs are invalid
- Deliverable:
  - Small CLI or script that takes a user task and returns validated structured output

### Week 2: RAG Fundamentals
Goal: Build a retrieval pipeline that is actually useful.
- Learn and implement:
  - Semantic chunking strategy
  - Embedding + vector storage
  - Baseline retrieval + answer generation
- Deliverable:
  - Ingest 20-50 docs and answer questions with source references

### Week 3: Retrieval Quality Upgrade
Goal: Improve relevance, not just retrieval speed.
- Learn and implement:
  - Hybrid search (BM25 + vector)
  - Reranking top-k results before final answer
  - Evaluation on a small question set
- Deliverable:
  - Side-by-side comparison: vector-only vs hybrid + rerank

### Week 4: Context + Production Readiness
Goal: Make the system robust under real limits.
- Learn and implement:
  - Context window management (top-k, summarization, truncation policies)
  - Basic observability (latency, token usage, retrieval quality notes)
  - Failure handling (empty retrieval, hallucination guardrails)
- Deliverable:
  - Final mini-project demo with README and architecture notes

## Tooling Choice (Pick One Stack)
Use one of:
- LlamaIndex
- LangChain

Vector DB options:
- Pinecone
- Weaviate
- pgvector

Recommended for fastest start:
- LangChain + pgvector (local-friendly, simple)

## Daily Execution Loop (60-120 min)
1. 15 min: read one focused concept
2. 30-60 min: implement one feature
3. 15 min: test with 3-5 realistic prompts/questions
4. 10 min: log what failed and what to fix tomorrow

## Definition of Done (Month 1)
You are done when all are true:
- Structured output is validated before use
- At least one function/tool call is integrated
- Retrieval uses hybrid search and reranking
- Context handling strategy is explicit and documented
- Final demo answers domain questions with cited sources

## Day 1 Checklist (Do This Now)
- Pick stack: `LangChain + pgvector` (or your preference)
- Create project folder: `month1-rag-foundation`
- Add one dataset (docs/notes/pdf text)
- Implement structured output schema + validator
- Build first simple `ask(question)` flow

### Day 1 Structure (Create This Yourself)
```text
month1-rag-foundation/
  README.md
  requirements.txt
  .env.example
  app.py
  data/
    knowledge_base.md
```

### What Each File Should Do
- `README.md`: setup + run instructions.
- `requirements.txt`: base deps (`openai`, `pydantic`, `python-dotenv`) for Day 1.
- `.env.example`: `OPENAI_API_KEY` and `OPENAI_MODEL` placeholders.
- `data/knowledge_base.md`: your first small dataset with doc IDs like `[DOC-1]`, `[DOC-2]`.
- `app.py`: first `ask(question)` CLI flow.
  - Load env variables.
  - Read local dataset.
  - Select relevant context (simple top-k is enough for Day 1).
  - Call model with JSON schema response format.
  - Validate response with Pydantic before printing.

### app.py Minimum Contract (Day 1)
Your validated output schema should include:
- `answer: str`
- `confidence: float` (0 to 1)
- `citations: list[str]`
- `needs_followup: bool`
- `followup_question: str | null`
