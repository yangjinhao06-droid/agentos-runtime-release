# Changelog

## v0.2.0

Unified AgentOS runtime release.

- Added `agentos.rag` local RAG primitives.
- Added `.txt`, `.md`, and `.pdf` document loading.
- Added chunking and BM25 keyword retrieval.
- Added `retrieve_knowledge` tool adapter.
- Added OpenAI Responses API client support.
- Added packaged examples under `agentos.examples`.
- Avoided exposing absolute local paths in RAG source and chunk identifiers.

## v0.1.0

Initial runtime distribution.

- Added `agentos-runtime` wheel distribution.
- Added minimal deterministic agent example.
- Added tool-call agent example.
- Added public API documentation.
- Added SHA256 checksum for release asset verification.
