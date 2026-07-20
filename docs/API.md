# agentos-runtime API

This document describes the public API surface intended for business projects. Imports should be made from `agentos` unless a lower-level module is explicitly needed.

## Core Runtime

### `AgentRegistry`

Loads and stores agent definitions from `agents.yaml`.

```python
from agentos import AgentRegistry

registry = AgentRegistry.from_file("agents.yaml")
```

Common usage:

- Load agent definitions.
- Attach tool registries.
- Expose capability cards for orchestration.

### `AgentRunner`

Dispatches a payload to a registered agent and returns an `AgentResultEnvelope`.

```python
from agentos import AgentRunner

runner = AgentRunner(registry)
result = runner.dispatch(
    run_id="run-1",
    job_id="job-1",
    agent="echo",
    payload={"message": "hello"},
)
```

Async dispatch is also available:

```python
result = await runner.adispatch(
    run_id="run-1",
    job_id="job-1",
    agent="echo",
    payload={"message": "hello"},
)
```

### `DeterministicAgent`

Base class for agents that do not need an LLM loop.

```python
from agentos import DeterministicAgent

class EchoAgent(DeterministicAgent):
    def run_task(self, task, context):
        return {"message": task.get("message", "")}
```

### `LLMAgent`

Base class for agents that call a model and optionally use tools.

```python
from agentos import AgentPayloadResult, LLMAgent

class ResearchAgent(LLMAgent):
    def parse_output(self, raw_text, payload, context):
        return AgentPayloadResult(status="ok", output={"text": raw_text})
```

## Tools

### `ToolRegistry`

Registers Python functions as runtime tools.

```python
from agentos import ToolRegistry

def fetch_source(source_id: str) -> str:
    return f"source:{source_id}"

tools = ToolRegistry()
tools.register(
    "fetch_source",
    fetch_source,
    description="Fetch a source by id.",
    input_contract={"source_id": "source id"},
)
```

### `AgentToolResult`

Use `AgentToolResult` when a tool needs to return structured runtime state or a smaller model-visible output.

```python
from agentos import AgentToolResult

return AgentToolResult(
    outputs=["runs/run-1/artifacts/report.md"],
    state_updates={"report_path": "runs/run-1/artifacts/report.md"},
    model_output={"report_path": "runs/run-1/artifacts/report.md"},
)
```

## RAG

`agentos.rag` provides lightweight local-document RAG primitives. This version is BM25 keyword retrieval, not embedding/vector search.

```python
from agentos.rag import KeywordRetriever, chunk_documents, load_documents

documents = load_documents("knowledge")
chunks = chunk_documents(documents, chunk_size=800, overlap=120)
retriever = KeywordRetriever(chunks)

results = retriever.retrieve("How does agentos RAG work?", top_k=4)
```

Supported input files:

- `.txt`
- `.md`
- `.pdf`

Expose a retriever as a read-only tool:

```python
from agentos.rag import retrieval_tool_registry

tools = retrieval_tool_registry(retriever, name="retrieve_knowledge")
```

RAG source and chunk identifiers are public model/tool outputs. The runtime keeps them relative to the knowledge root and avoids absolute local paths.

## Model Clients

Default model calls use the configured OpenAI-compatible chat client.

Responses API support is also available:

```python
from agentos import ResponsesModelClient

agent = MyAgent(
    name="my_agent",
    llm=ResponsesModelClient.from_env(),
)
```

For local Codex provider reuse:

```python
agent = MyAgent(
    name="my_agent",
    llm=ResponsesModelClient.from_codex(reasoning_effort="ultra"),
)
```

## Context

### `RunState`

Shared mutable state for one run.

```python
from agentos import RunState

state = RunState({"phase": "extract"})
```

### `ContextResource`

Generic reference to resources that business agents can interpret.

```python
from agentos import ContextResource

resource = ContextResource(
    resource_id="doc-1",
    kind="document",
    uri="file:///data/doc.txt",
)
```

## `agents.yaml`

Minimal deterministic agent:

```yaml
agents:
  - agent_id: echo
    import_path: agents.EchoAgent
    skill: |
      Echo the message payload.
```

LLM agent with an external tool:

```yaml
agents:
  - agent_id: research_agent
    import_path: agents.ResearchAgent
    when_to_use: Answer questions from available sources.
    input_keys: [question, source_ids]
    output_keys: [answer]
    model: gpt-5.5
    optional: false
    skill: |
      You are a research agent.
    external_tools:
      - fetch_source
```

## Result Contract

`AgentRunner.dispatch()` returns an `AgentResultEnvelope`.

Business code should treat these fields as the stable contract:

- `status`: execution status, such as `ok` or error status.
- `output`: agent output payload.
- `error`: error information when execution fails.
- `logs`: runtime logs.
- `artifacts`: generated artifact references.

## Packaged Examples

The wheel includes runnable examples:

```bash
python -m agentos.examples.minimal_agent.run
python -m agentos.examples.tool_call_agent.run
python -m agentos.examples.minimal_rag.main "How does agentos RAG work?"
```

## Compatibility Rule

Business projects should depend on public imports from `agentos` and avoid importing private internals from deep runtime modules unless agreed with the runtime maintainer.

Allowed:

```python
from agentos import AgentRegistry, AgentRunner, ToolRegistry
```

Avoid:

```python
from agentos.runtime.loop import AgentLoop
```

Deep imports may change between versions.
