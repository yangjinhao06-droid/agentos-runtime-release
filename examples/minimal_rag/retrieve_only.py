from __future__ import annotations

import sys
from pathlib import Path

from agentos.rag import SUPPORTED_SUFFIXES, KeywordRetriever, chunk_documents, load_file


ROOT = Path(__file__).resolve().parent
KNOWLEDGE_DIR = ROOT / "knowledge"


def main() -> None:
    query = " ".join(sys.argv[1:]).strip() or "How does agentos RAG work?"
    documents = load_knowledge()
    chunks = chunk_documents(documents, chunk_size=800, overlap=120)
    retriever = KeywordRetriever(chunks)
    results = retriever.retrieve(query, top_k=4)

    print(f"documents={len(documents)} chunks={len(chunks)} results={len(results)}")
    for index, result in enumerate(results, 1):
        print(f"\n[{index}] {result.chunk.source} score={result.score:.4f}")
        print(result.chunk.text[:500])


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
