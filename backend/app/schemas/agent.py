from typing import Literal, Any

from pydantic import BaseModel, Field, model_validator


class AgentDecision(BaseModel):
    action: Literal["respond", "tool_call"] = Field(
        description="Whether to respond directly or request a tool execution"
    )

    response: str = Field(
        default="",
        description="A user-facing response. Empty when requesting a tool."
    )

    tool_name: str | None = Field(
        default=None,
        description="Name of the requested tool, if applicable"
    )

    tool_input: dict[str, Any] = Field(
        default_factory=dict,
        description="Arguments required by the requested tool"
    )

    requires_approval: bool = Field(
        default=False,
        description="Whether the proposed action requires human approval"
    )

    reasoning_summary: str = Field(
        default="No reasoning summary provided.",
        description="A brief explanation of the decision, without private chain-of-thought"
    )

    @model_validator(mode="after")
    def validate_tool_call(self):
        if self.action == "tool_call" and not self.tool_name:
            raise ValueError(
                "tool_name is required when action is tool_call"
            )

        if self.action == "respond":
            self.tool_name = None
            self.tool_input = {}
            self.requires_approval = False

        return self