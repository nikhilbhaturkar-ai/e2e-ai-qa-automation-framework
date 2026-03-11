import json
from openai import OpenAI,AzureOpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
azure_client = AzureOpenAI(
    api_key=os.environ["AZURE_OPENAI_KEY"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    azure_deployment=os.environ["AZURE_OPENAI_DEPLOYMENT"],
    api_version=os.environ["AZURE_API_VERSION"]
)
class AIAgent:

    def __init__(self, tools):

        self.tools = tools

    async def run(self, scenario):
        prompt = f"""You are a QA automation agent.
        Convert the scenario into tool calls.
        Available tools:
        navigate(url)
        click(text)
        fill(label, value)
        login_bd(url)
        
        Scenario:{scenario}
        Return JSON list of tool calls.
        Example response:
        {{"tool_calls":[{{"tool":"navigate","args":{{"url":"https://bd-app-url.com"}}}}, {{"tool":"login_bd","args":{{"url":"https://bd-app-url.com"}}}}]}}
        """
        
        response = azure_client.chat.completions.create(
            model=os.environ["AZURE_OPENAI_MODEL"],
            messages=[{"role":"user","content":prompt}],
            response_format={"type":"json_object"}
        )
        print(response)
        tool_calls = json.loads(response.choices[0].message.content) # type: ignore
        print(tool_calls)
        
        for tool in tool_calls['tool_calls']:
            tool_name = tool['tool']
            args= tool["args"]
            if tool_name == 'login_bd':
                await self.tools.navigate(args["url"])
                print("Navigate to", args['url'], "and perform login")
            elif tool_name == 'navigate':
                await self.tools.navigate(args["url"])
                print("Navigate to", args['url'])
            elif tool_name == 'click':
                await self.tools.click(args["text"])
                print("Click on", args['text'])
            elif tool_name == 'fill':
                await self.tools.fill(args["label"], args["value"])
                print("Fill", args['label'], "with", args['value'])
            elif tool_name == "login_mm":
                await self.tools.login_mm(args["url"])