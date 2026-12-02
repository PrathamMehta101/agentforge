import asyncio
import uuid

from app.agents.config import AgentConfig
from app.agents.executor import execute_agent


async def main():

    config = AgentConfig(
        name="AgentForge Assistant",
        description="A general-purpose business operations agent",
        system_prompt=(
            "You are AgentForge, a helpful business operations "
            "assistant. Answer clearly and concisely."
        ),
        temperature=0.2,
        max_iterations=5,
    )

    result = await execute_agent(
        config=config,
        user_message="Explain what an AI agent is in two sentences.",
        execution_id=str(uuid.uuid4()),
        agent_id=str(uuid.uuid4()),
    )

    print("\n--- AGENT RESPONSE ---\n")
    print(result["messages"][-1].content)

    print("\n--- EXECUTION STATUS ---")
    print(result["status"])


if __name__ == "__main__":
    asyncio.run(main())
