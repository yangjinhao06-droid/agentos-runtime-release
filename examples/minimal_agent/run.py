from __future__ import annotations

from pathlib import Path

from agentos import AgentRegistry, AgentRunner


ROOT = Path(__file__).resolve().parent


registry = AgentRegistry.from_file(ROOT / "agents.yaml", workspace_root=ROOT / "runs")
runner = AgentRunner(registry)

result = runner.dispatch(
    run_id="demo-run",
    job_id="echo-1",
    agent="echo",
    payload={"message": "hello agentos"},
)

print(result.output)
