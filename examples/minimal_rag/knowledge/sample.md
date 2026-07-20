# AgentOS Runtime Notes

agentos-runtime provides an agent registry, agent runner, context injection,
tool execution, event tracing, and artifact management.

The RAG module is a minimal local retrieval layer. It can load text, Markdown,
and PDF files, split them into overlapping chunks, and rank chunks with BM25
keyword retrieval.

Business projects can use pre-retrieval before an LLM call, or register a
retriever as the read-only `retrieve_knowledge` tool.

How does agentos RAG work? It loads local knowledge files, creates chunks,
retrieves relevant chunks by keyword score, and passes the retrieved context to
an agent prompt.
