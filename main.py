import asyncio
from automation.browser_manager import BrowserManager
from mcp_server.playwright_tools import PlaywrightTools
from agent.ai_agent import AIAgent

async def main(): 
    scenario = "navigate to google and search 'playwright mcp'"
    # browser = BrowserManager()
    # page = await browser.get_session("test-session")  # type: ignore
    pw_tools = PlaywrightTools()
    mcp_client,tools_list=await pw_tools.get_playwright_client()
    agent = AIAgent(mcp_client,tools_list)
    await agent.run(scenario)

if __name__ == "__main__":
    asyncio.run(main())