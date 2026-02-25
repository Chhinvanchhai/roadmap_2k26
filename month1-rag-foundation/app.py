import argparse
import json
import os
import re
from pathlib import Path
from typing import List

from dotenv import load_dotenv
from openai import OpenAI
from openai import APIConnectionError
from openai import BadRequestError
from openai import RateLimitError
from pydantic import BaseModel, Field, ValidationError


class AnswerPayload(BaseModel):
    answer: str = Field(min_length=1)
    confidence: float = Field(ge=0.0, le=1.0)
    citations: List[str] = Field(default_factory=list)
    needs_followup: bool
    followup_question: str | None = None


def tokenize(text: str) -> set[str]:
    return set(re.findall(r"[a-zA-Z0-9]+", text.lower()))


def load_sections(path: Path) -> list[str]:
    raw = path.read_text(encoding="utf-8")
    chunks = [chunk.strip() for chunk in raw.split("\n\n") if chunk.strip()]
    return chunks


def retrieve_context(question: str, sections: list[str], top_k: int = 3) -> str:
    q_tokens = tokenize(question)
    scored: list[tuple[int, str]] = []

    for section in sections:
        score = len(q_tokens.intersection(tokenize(section)))
        scored.append((score, section))

    scored.sort(key=lambda x: x[0], reverse=True)
    selected = [section for score, section in scored[:top_k] if score > 0]
    if not selected:
        selected = sections[:1]

    return "\n\n".join(selected)


def ask(question: str, model: str, api_key: str, project_dir: Path, base_url: str | None = None) -> AnswerPayload:
    kb_path = project_dir / "data" / "knowledge_base.md"
    sections = load_sections(kb_path)
    context = retrieve_context(question, sections)

    client = OpenAI(api_key=api_key, base_url=base_url)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You answer only from provided context. "
                    "Always include citations using doc ids like [DOC-2]."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Context:\n{context}\n\n"
                    f"Question: {question}\n\n"
                    "Return a JSON object with exactly these keys: "
                    "answer, confidence, citations, needs_followup, followup_question. "
                    "Do not include markdown."
                ),
            },
        ],
        response_format={"type": "json_object"},
    )

    raw = response.choices[0].message.content or "{}"
    data = json.loads(raw)
    return AnswerPayload.model_validate(data)


def main() -> None:
    project_dir = Path(__file__).resolve().parent

    # Load .env from project dir first, then workspace root as fallback.
    load_dotenv(project_dir / ".env")
    load_dotenv(project_dir.parent / ".env")

    parser = argparse.ArgumentParser(description="Day 1 ask(question) starter")
    parser.add_argument("--question", required=True, help="Question to ask")
    args = parser.parse_args()

    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    base_url = os.getenv("OPENAI_BASE_URL")
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key and base_url:
        # Local OpenAI-compatible servers (e.g. Ollama) often accept any non-empty key.
        api_key = "local-dev-key"
    if not api_key:
        raise SystemExit(
            "Missing OPENAI_API_KEY. Add it to month1-rag-foundation/.env "
            "or set it in your environment."
        )

    try:
        result = ask(
            args.question,
            model=model,
            api_key=api_key,
            project_dir=project_dir,
            base_url=base_url,
        )
        print(json.dumps(result.model_dump(), indent=2))
    except APIConnectionError as exc:
        raise SystemExit(
            "Cannot connect to model server. If using local mode, start Ollama and set OPENAI_BASE_URL."
        ) from exc
    except RateLimitError as exc:
        raise SystemExit(
            "OpenAI quota/billing issue (429 insufficient_quota). "
            "Check platform.openai.com billing and usage for this API key."
        ) from exc
    except BadRequestError as exc:
        raise SystemExit(f"OpenAI request failed: {exc}")
    except FileNotFoundError:
        raise SystemExit("Missing month1-rag-foundation/data/knowledge_base.md")
    except ValidationError as exc:
        raise SystemExit(f"Model output failed validation: {exc}")


if __name__ == "__main__":
    main()
