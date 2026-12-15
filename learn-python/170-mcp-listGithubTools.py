import os, asyncio
from agents.mcp import MCPServerStreamableHttp, MCPServerStreamableHttpParams

GITHUB_PARAMS: MCPServerStreamableHttpParams = {
    "url": "https://api.githubcopilot.com/mcp/",
    "headers": {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
}

async def list_github_tools():
    async with MCPServerStreamableHttp(params=GITHUB_PARAMS) as github:

        # compare to list_tools
        for t in await github.list_github_tools():
            print(t.name)

asyncio.run(list_github_tools())
