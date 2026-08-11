import asyncio
import os
from backboard import BackboardClient

async def main():
    client = BackboardClient(
        api_key=os.getenv("BACKBOARD_API_KEY")
    )

    response = await client.send_message(
        "Hello AgentScout! Who are you?",
        assistant_id=os.getenv("BACKBOARD_ASSISTANT_ID"),
        llm_provider="openai",
        model_name="gpt-5-mini",
        stream=False,
    )

    print("AgentScout:", response.content)

asyncio.run(main())