
import asyncio
import uuid

from app.agents.config import AgentConfig
from app.agents.executor import execute_agent


async def main():

    config = AgentConfig(
        name="AgentForge Assistant",
        description="A business operations AI agent",
        system_prompt=(
            "You are AgentForge. Answer directly when possible. "
            "You have no tools available yet. Never invent tools."
        ),
        temperature=0.2,
        max_iterations=5,
    )

    result = await execute_agent(
        config=config,
        user_message="What is AgentForge?",
        execution_id=str(uuid.uuid4()),
        agent_id=str(uuid.uuid4()),
    )

    print("\n--- AGENT RESPONSE ---")
    print(result["messages"][-1].content)

    print("\n--- STRUCTURED DECISION ---")
    print(result["decision"])

    print("\n--- EXECUTION STATUS ---")
    print(result["status"])


if __name__ == "__main__":
    asyncio.run(main())
