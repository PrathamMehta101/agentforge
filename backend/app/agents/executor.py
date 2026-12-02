import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, AIMessage
from langgraph.graph import StateGraph, START, END

from app.agents.state import AgentState
from app.agents.config import AgentConfig
from app.agents.prompts import SYSTEM_PROMPT
from app.schemas.agent import AgentDecision


load_dotenv()


def create_agent_graph(config: AgentConfig):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing")

    llm = ChatGroq(
        model=config.model,
        temperature=config.temperature,
        api_key=api_key,
    )

    # Convert the LLM into a structured-output model
    structured_llm = llm.with_structured_output(
        AgentDecision,
        method="function_calling",
    )

    async def agent_node(state: AgentState):

        messages = [
            SystemMessage(
                content=config.system_prompt or SYSTEM_PROMPT
            ),
            *state["messages"],
        ]

        decision = await structured_llm.ainvoke(messages)

        decision_data = decision.model_dump()

        assistant_message = AIMessage(
            content=decision.response
        )

        return {
            "messages": [assistant_message],
            "decision": decision_data,
            "status": (
                "completed"
                if decision.action == "respond"
                else "awaiting_tool"
            ),
            "error": None,
        }

    workflow = StateGraph(AgentState)

    workflow.add_node("agent", agent_node)

    workflow.add_edge(START, "agent")
    workflow.add_edge("agent", END)

    return workflow.compile()


async def execute_agent(
    config: AgentConfig,
    user_message: str,
    execution_id: str,
    agent_id: str,
):

    from langchain_core.messages import HumanMessage

    graph = create_agent_graph(config)

    initial_state = {
        "messages": [HumanMessage(content=user_message)],
        "execution_id": execution_id,
        "agent_id": agent_id,
        "status": "running",
        "decision": None,
        "tool_results": [],
        "error": None,
    }

    result = await graph.ainvoke(initial_state)

    return result
