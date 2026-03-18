from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_mcp_adapters.tools import load_mcp_tools
import json

class PlaywrightTools:

    def __init__(self):
        pass    

    AVAILABLE_TOOLS_FILE = "available_tools.txt"
    MCP_CONFIG_FILE = './mcp_server/mcp_config.json'

    async def initialize_tools(self,mcp_name,session):
        # Session is initialized and ready to use
        tools = await load_mcp_tools(session)
        with open(self.AVAILABLE_TOOLS_FILE, "a") as f:
            f.write(f"Tools for MCP server: {mcp_name}\n")
            for tool in tools:
                f.write(f"{tool.name}({', '.join(tool.args)}): {tool.description}\n")

        # A method to read all available tools from available_tools.txt and create a string to pass in prompt
        with open(self.AVAILABLE_TOOLS_FILE, "r") as f:
            tools_list = f.read()
        return tools_list
        
    async def get_playwright_client(self):
        with open(self.MCP_CONFIG_FILE, 'r') as f:
            mcp_config = json.load(f)
        mcp_client=MultiServerMCPClient(mcp_config,tool_name_prefix=True)
        tools=[]
        for mcp_name in mcp_config:
            async with mcp_client.session(mcp_name) as session:
                new_tools = await self.initialize_tools(mcp_name,session)
                tools.extend(new_tools)
        return mcp_client,tools    

    
