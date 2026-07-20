from __future__ import annotations

from agentos import DeterministicAgent


class EchoAgent(DeterministicAgent):
    def run_task(self, task, context):
        return {
            "message": task.get("message", ""),
            "skill": context.skill,
        }
