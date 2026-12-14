import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

filesystem_server_params = StdioServerParameters(
    command="npx",
    args=[
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "--read-only",
        "/home/mikeonuf/Documenti/Materiale di studio"
    ]
)