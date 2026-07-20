from __future__ import annotations

from pathlib import Path

from agentos import AgentLimits, AgentRegistry, AgentRunner, ToolRegistry


ROOT = Path(__file__).resolve().parent


def lookup_fact(topic: str) -> str:
    facts = {
        "agentos": "agentos-runtime provides agent registry, tool execution, context, and event tracing.",
    }
    return facts.get(topic.lower(), f"No fact found for {topic}.")


tools = ToolRegistry()
tools.register(
    "lookup_fact",
    lookup_fact,
    description="Look up a short fact by topic.",
    input_contract={
        "type": "object",
        "required": ["topic"],
        "properties": {
            "topic": {
                "type": "string",
                "description": "Topic name to look up.",
            }
        },
    },
)

registry = AgentRegistry.from_file(
    ROOT / "agents.yaml",
    tools=tools,
    workspace_root=ROOT / "runs",
)
runner = AgentRunner(registry)

result = runner.dispatch(
    run_id="tool-demo-run",
    job_id="question-1",
    agent="tool_calling_agent",
    payload={"question": "What is agentos?"},
    limits=AgentLimits(max_steps=4, max_tokens=2048, timeout_seconds=60),
)

print(result.output)
