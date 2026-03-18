from langchain_mcp_adapters.client import MultiServerMCPClient

from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()
import json
from langchain_openai import AzureChatOpenAI
import os
from dotenv import load_dotenv
load_dotenv()
from langchain.agents import create_agent

# client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
azure_client = AzureChatOpenAI(
    api_key=os.environ["AZURE_OPENAI_KEY"], # type: ignore
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    azure_deployment=os.environ["AZURE_OPENAI_DEPLOYMENT"],
    api_version=os.environ["AZURE_API_VERSION"],
)
class AIAgent:

    def __init__(self, mcp_client):

        self.mcp_client = mcp_client

    async def run(self, scenario):
        try:
            tools=await self.mcp_client.get_tools()
            azure_client_tools= azure_client.bind_tools(tools)
            response = await azure_client_tools.ainvoke(scenario)
            return response
        except Exception as e:
            print(f"Error occurred: {e}")