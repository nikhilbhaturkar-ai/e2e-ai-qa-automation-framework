import json
from openai import AzureOpenAI
from langchain_ollama import OllamaLLM
import os
from dotenv import load_dotenv
load_dotenv()
from langchain_mcp_adapters.tools import load_mcp_tools

azure_client = AzureOpenAI(
    api_key=os.environ["AZURE_OPENAI_KEY"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    azure_deployment=os.environ["AZURE_OPENAI_DEPLOYMENT"],
    api_version=os.environ["AZURE_API_VERSION"],
)

ollama_client = OllamaLLM(model="gemma3:1b")

class AIAgent:

    def __init__(self,mcp_client, tools_list):
        self.mcp_client = mcp_client
        self.tools_list = tools_list

    AVAILABLE_TOOLS_FILE = "available_tools.txt"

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
            {{"mcp_server": "mymcp", 
             "tool_calls": 
            [
             {{"tool": "navigate_to_google_and_search", "args": {{"query": "information about playwright mcp"}}}}
            ]
            }}
            """
            
            if ollama_client:
                response = await ollama_client.ainvoke(prompt)
                tool_calls = json.loads(response) # type: ignore
                print(tool_calls)
            else:     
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