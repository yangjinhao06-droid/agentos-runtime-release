from __future__ import annotations

from agentos import AgentPayloadResult, LLMAgent


class ToolCallingAgent(LLMAgent):
    def parse_output(self, raw_text, payload, context):
        return AgentPayloadResult(
            status="ok",
            output={
                "question": payload.get("question"),
                "answer": raw_text,
            },
        )
