# Minimal RAG Example

This example demonstrates the `agentos.rag` APIs.

Install the runtime first:

```bash
pip install "agentos-runtime @ https://github.com/yangjinhao06-droid/agentos-runtime-release/releases/download/v0.2.0/agentos_runtime-0.2.0-py3-none-any.whl"
```

Run retrieval only, without model credentials:

```bash
python retrieve_only.py "How does agentos RAG work?"
```

Run the full RAG agent, with model credentials configured:

```bash
python main.py "How does agentos RAG work?"
```

The sample knowledge lives in `knowledge/`. In a business project, put your own
`.txt`, `.md`, or `.pdf` files there.
