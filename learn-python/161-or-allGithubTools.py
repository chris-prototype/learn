import os, asyncio
from openai import AsyncOpenAI
from agents import Agent, Runner, OpenAIChatCompletionsModel, set_tracing_disabled
from agents.mcp import MCPServerStreamableHttp, MCPServerStreamableHttpParams

set_tracing_disabled(True)

client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

GITHUB_PARAMS: MCPServerStreamableHttpParams = {
    "url": "https://api.githubcopilot.com/mcp/",
    "headers": {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
}

# cost 28K tokens b.c. of mcp_servers=[github]
async def main():
    async with MCPServerStreamableHttp(params=GITHUB_PARAMS) as github:
        agent = Agent(
            name="gh",
            model=OpenAIChatCompletionsModel(model="openai/gpt-6-luna", openai_client=client),
            mcp_servers=[github],
        )
        res = await Runner.run(agent, "List my 5 most recently updated repos")
        print(res.final_output)

asyncio.run(main())