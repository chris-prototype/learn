import os
import asyncio
from openai import AsyncOpenAI
from agents import (
    Agent,
    Runner,
    OpenAIChatCompletionsModel,
    set_tracing_disabled,
)
from agents.mcp import (
    MCPServerStreamableHttp,
    MCPServerStreamableHttpParams,
    create_static_tool_filter,
)

set_tracing_disabled(True)  # avoids tracing errors when not using an OpenAI key

client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

GITHUB_PARAMS: MCPServerStreamableHttpParams = {
    "url": "https://api.githubcopilot.com/mcp/",
    "headers": {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
}


def github_server(*tools: str) -> MCPServerStreamableHttp:
    return MCPServerStreamableHttp(
        name="github",
        params=GITHUB_PARAMS,
        tool_filter=create_static_tool_filter(allowed_tool_names=list(tools)),
    )


async def main():
    async with github_server("create_repository") as github:
        agent = Agent(
            name="gh",
            model=OpenAIChatCompletionsModel(
                model="openai/gpt-6-luna", openai_client=client
            ),
            mcp_servers=[github],
        )
        res = await Runner.run(agent, "Create a private repo named test-repo")
        print(res.final_output)


if __name__ == "__main__":
    asyncio.run(main())

# Created the private repository: https://github.com/chris-prototype/test-repo