import asyncio

from src.config import client

agent = client.create_agent(
    instructions="""
    1) A robot may not injure a human being...
    2) A robot must obey orders given it by human beings...
    3) A robot must protect its own existence...

    Give me the TLDR in exactly 5 words.
    """
)


async def main():
    result = await agent.run("Summarize the Three Laws of Robotics")
    print(result.text)


if __name__ == "__main__":
    asyncio.run(main())
