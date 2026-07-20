from __future__ import annotations

import sys
from pathlib import Path
from uuid import uuid4

from agentos import (
    AgentLimits,
    AgentPayloadResult,
    AgentRegistry,
    AgentRunner,
    LLMAgent,
)
from agentos.rag import (
    SUPPORTED_SUFFIXES,
    KeywordRetriever,
    RetrievalResult,
    chunk_documents,
    load_file,
)


ROOT = Path(__file__).resolve().parent
KNOWLEDGE_DIR = ROOT / "knowledge"


class MinimalRAGAgent(LLMAgent):
    def __init__(self, *, retriever: KeywordRetriever, top_k: int = 4, **kwargs) -> None:
        super().__init__(**kwargs)
        self.retriever = retriever
        self.top_k = top_k

    def run_payload(self, payload, context) -> AgentPayloadResult:
        question = str(payload.get("question", "")).strip()
        if not question:
            raise ValueError("question cannot be empty")
        results = self.retriever.retrieve(question, top_k=self.top_k)
        return super().run_payload(
            {**payload, "question": question, "_rag_results": results},
            context,
        )

    def user_prompt(self, payload, context) -> str:
        blocks = []
        for index, result in enumerate(self._results(payload), 1):
            blocks.append(f"[{index}] Source: {result.chunk.source}\n{result.chunk.text}")
        retrieved_context = "\n\n".join(blocks) or "(no relevant context retrieved)"
        return (
            "Answer only from the retrieved context below. If the context is "
            "insufficient, say so. Cite sources with [1], [2], etc.\n\n"
            f"## Question\n{payload['question']}\n\n"
            f"## Retrieved Context\n{retrieved_context}"
        )

    def parse_output(self, raw_text, payload, context) -> AgentPayloadResult:
        sources = [
            {
                "citation": index,
                "source": result.chunk.source,
                "chunk_id": result.chunk.chunk_id,
                "score": round(result.score, 4),
            }
            for index, result in enumerate(self._results(payload), 1)
        ]
        return AgentPayloadResult(
            status="ok",
            output={"answer": raw_text.strip(), "sources": sources},
        )

    def _results(self, payload: dict) -> tuple[RetrievalResult, ...]:
        return tuple(
            item for item in payload.get("_rag_results", ())
            if isinstance(item, RetrievalResult)
        )


def main() -> None:
    question = " ".join(sys.argv[1:]).strip() or "How does agentos RAG work?"
    documents = load_knowledge()
    chunks = chunk_documents(documents, chunk_size=800, overlap=120)
    retriever = KeywordRetriever(chunks)

    agent = MinimalRAGAgent(
        name="minimal_rag",
        retriever=retriever,
        top_k=4,
        skill="You are a careful research assistant. Answer only from retrieved context.",
    )
    registry = AgentRegistry()
    registry.register(agent)
    result = AgentRunner(registry).dispatch(
        run_id=f"minimal-rag-{uuid4().hex[:8]}",
        job_id="minimal-rag-question",
        agent="minimal_rag",
        payload={"question": question},
        limits=AgentLimits(max_steps=1, timeout_seconds=120),
    )

    print(result.output)


def load_knowledge():
    files = sorted(
        path
        for path in KNOWLEDGE_DIR.rglob("*")
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_SUFFIXES
        and path.name.lower() != "readme.md"
    )
    return tuple(
        document
        for path in files
        for document in load_file(path, source_root=KNOWLEDGE_DIR)
    )


if __name__ == "__main__":
    main()
