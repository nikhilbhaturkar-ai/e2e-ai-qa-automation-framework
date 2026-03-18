"""
MCP Server using fastmcp with tools for URL navigation and search.
"""
from fastmcp import FastMCP
mcp = FastMCP("mymcp")

sessions = {}
playwright_instance = None

from playwright.async_api import async_playwright

async def get_session(session_id: str):
    """Get or create a browser session with the given session ID.
    Args:
    session_id: Unique identifier for the browser session
    Returns:
    A page object for the browser session
    """
    global sessions, playwright_instance

    if session_id not in sessions:

        if playwright_instance is None:
            playwright_instance = await async_playwright().start()

        browser = await playwright_instance.chromium.launch(headless=False,args=["--remote-debugging-port=9222"])
        if browser.contexts:
            context = browser.contexts[0]
        else:
            context = await browser.new_context()
        page = await context.new_page()
        sessions[session_id] = {
            "browser": browser,
            "context": context,
            "page": page
        }
    return sessions[session_id].get("page")

@mcp.tool()
async def navigate_to_google_and_search(query: str) -> str:
    """
    Navigate to google and perform a search.
    Args:
        query: The search query string
    Returns:
        Status message indicating navigation result
    """
    
    try:
        # Implementation for navigating to URL
        page = await get_session("test-session")  # Ensure the browser is initialized
        await page.goto("https://www.google.com")  # type: ignore # Example: using Playwright's goto method
        # Implementation for search functionality
        await page.fill("//textarea[@aria-label='Search']", query)  # type: ignore # Example: filling search input
        await page.click("//input[@aria-label='Google Search']")  # type: ignore # Example: pressing Enter
        return f"{{\"status\": \"Search results for: {query}\"}}"
        
    except Exception as e:
        return f"{{\"error\": \"Error searching for '{query}': {str(e)}\"}}"


@mcp.tool()
async def search(query: str) -> str:
    """
    Search using the provided query.
    Args:
        query: The search query string
    Returns:
        Search results
    """
    try:
        page = await get_session("test-session")  # Ensure the browser is initialized
        await page.fill("//textarea[@aria-label='Search']", query)  # type: ignore # Example: filling search input
        await page.click("//input[@aria-label='Google Search']")  # type: ignore # Example: pressing Enter
        return f"{{\"status\": \"Search results for: {query}\"}}"
        
    except Exception as e:
        return f"{{\"error\": \"Error performing search for '{query}': {str(e)}\"}}"
    
if __name__ == "__main__":
    mcp.run(transport="stdio")