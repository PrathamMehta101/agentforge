from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    execution_id: str
    agent_id: str
    status: str
    decision: dict | None
    tool_results: list[dict]
    iteration_count: int
    error: str | None