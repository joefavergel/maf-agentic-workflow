from app.workflows.client import get_maf_client

chat_client = get_maf_client()
agent = chat_client.create_agent(
    instructions="""
    1) A robot may not injure a human being...
    2) A robot must obey orders given it by human beings...
    3) A robot must protect its own existence...

    Give me the TLDR in exactly 5 words.
    """
)


async def call_agent(query: str):
    result = await agent.run(query)
    return result.text
