from pydantic import BaseModel, Field


class AgentConfig(BaseModel):
    name: str

    description: str

    system_prompt: str

    model: str = "llama-3.3-70b-versatile"

    temperature: float = Field(
        default=0.2,
        ge=0,
        le=2
    )

    max_iterations: int = Field(
        default=10,
        ge=1,
        le=30
    )

    enabled_tools: list[str] = Field(
        default_factory=list
    )

    require_approval: bool = True
