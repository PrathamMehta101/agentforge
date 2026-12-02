from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage
from langgraph.graph import StateGraph, START, END

from app.agents.state import AgentState
from app.agents.config import AgentConfig
from app.agents.prompts import SYSTEM_PROMPT

from dotenv import load_dotenv
load_dotenv()

def create_agent_graph(config: AgentConfig):

    # Initialize the language model
    llm = ChatGroq(
        model=config.model,
        temperature=config.temperature,
    )

    # Define the agent node
    async def agent_node(state: AgentState):

        messages = [
            SystemMessage(
                content=config.system_prompt or SYSTEM_PROMPT
            ),
            *state["messages"]
        ]

        response = await llm.ainvoke(messages)

        return {
            "messages": [response],
            "status": "completed",
            "error": None,
        }

    # Construct the graph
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
        "tool_results": [],
        "error": None,
    }

    result = await graph.ainvoke(initial_state)

    return result
