import asyncio

from automation.browser_manager import BrowserManager
from mcp_server.playwright_tools import PlaywrightTools
from agent.ai_agent import AIAgent
import json


async def main(): 
    scenario = input("Enter test scenario:\n")
    browser = BrowserManager()
    page = await browser.start()
    tools = PlaywrightTools(page)
    agent = AIAgent(tools)
    await agent.run(scenario)

asyncio.run(main())