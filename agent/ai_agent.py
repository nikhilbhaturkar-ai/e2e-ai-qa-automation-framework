import json
from openai import AzureOpenAI
import os
from dotenv import load_dotenv
load_dotenv()
from langchain_mcp_adapters.tools import load_mcp_tools

# client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
azure_client = AzureOpenAI(
    api_key=os.environ["AZURE_OPENAI_KEY"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    azure_deployment=os.environ["AZURE_OPENAI_DEPLOYMENT"],
    api_version=os.environ["AZURE_API_VERSION"],
)
class AIAgent:

    def __init__(self,mcp_client, tools_list):
        self.mcp_client = mcp_client
        self.tools_list = tools_list

    AVAILABLE_TOOLS_FILE = "available_tools.txt"

    # async def initialize_tools(self,session):
    #     # Session is initialized and ready to use
    #     tools = await load_mcp_tools(session)
    #     with open("available_tools.txt", "a") as f:
    #         for tool in tools:
    #             f.write(f"{tool.name}({', '.join(tool.args)}): {tool.description}\n\n")

    #     # A method to read all available tools from available_tools.txt and create a string to pass in prompt
    #     with open("available_tools.txt", "r") as f:
    #         tools_list = f.read()
    #     return tools_list

    # async def get_mcp_list(self):
    #     mcp_list = []
    #     with open('./mcp_server/mcp_config.json', 'r') as f:
    #         mcp_json = json.load(f)
    #         for mcp_name in mcp_json:
    #             mcp_list.append(mcp_name)  # type: ignore
    #     return mcp_list
    
    # async def get_tools_for_mcp(self):
    #     tools = []
    #     sessions = []
    #     mcp_list = await self.get_mcp_list()
    #     for mcp in mcp_list:
    #         async with self.mcp_client.session(mcp) as session:
    #             new_tools = await self.initialize_tools(session)
    #             sessions.append(session)  # type: ignore
    #         tools.extend(new_tools)
    #     return tools, sessions

    async def run(self, scenario):
        try:
            # tools, sessions = await self.get_tools_for_mcp()
            with open(self.AVAILABLE_TOOLS_FILE, "r") as f:
                tools_list = f.readlines()

            prompt = f"""You are a QA automation agent.
            Convert the scenario into tool calls.
            Available tools:
            {tools_list}
                
            Scenario:{scenario}
            Return JSON list of tool calls along with MCP server name.
            Example response:
            {{"mcp_server": "playwright", 
             "tool_calls": 
            [
             {{"tool": "navigate_to_google_and_search", "args": {{"query": ""}}}}
            ]
            }}
            """
            # {{"tool_calls":[{{"tool":"navigate","args":{{"page":page,"url":"https://bd-app-url.com"}}}}]}}    
            response = azure_client.chat.completions.create(
                model=os.environ["AZURE_OPENAI_MODEL"],
                messages=[{"role":"user","content":prompt}],
                response_format={"type":"json_object"})
            # print(response)
            tool_calls = json.loads(response.choices[0].message.content) # type: ignore
            print(tool_calls)
            
            for tool in tool_calls['tool_calls']:
                mcp_server_name=tool_calls['mcp_server']
                async with self.mcp_client.session(mcp_server_name) as session:            
                    for tool in tool_calls['tool_calls']:
                        tool_name = tool['tool']
                        args= tool["args"]
                        print(f"Calling tool: {tool_name} with args: {args}") # type: ignore
                        await session.call_tool(tool_name, args)
        except Exception as e:
            print(f"Error occurred: {e}")