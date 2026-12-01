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
    create_static_tool_filter,
)

set_tracing_disabled(True)  # avoids tracing errors when not using an OpenAI key

ALLOWED_TOOLS = [
    "create_repository",
]


def github_server() -> MCPServerStreamableHttp:
    return MCPServerStreamableHttp(
        name="github",
        params={
            "url": "https://api.githubcopilot.com/mcp/",
            "headers": {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
        },
        tool_filter=create_static_tool_filter(allowed_tool_names=ALLOWED_TOOLS),
    )


async def main():
    PROMPT = "Create a private repo named test-repo"
    async with github_server() as github:
        agent = Agent(
            name="gh",
            model=OpenAIChatCompletionsModel(
                model="openai/gpt-6-luna",
                openai_client=AsyncOpenAI(
                    base_url="https://openrouter.ai/api/v1",
                    api_key=os.environ["OPENROUTER_API_KEY"],
                ),
            ),
            mcp_servers=[github],
        )
        response = await Runner.run(agent, PROMPT)
        print(response.final_output)


if __name__ == "__main__":
    asyncio.run(main())