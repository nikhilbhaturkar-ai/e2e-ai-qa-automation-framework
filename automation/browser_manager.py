from playwright.async_api import async_playwright

sessions = {}
playwright_instance = None

class BrowserManager:
    def __init__(self):
        pass
        
    async def get_session(self,session_id: str):
        global sessions, playwright_instance

        if session_id not in sessions:

            if playwright_instance is None:
                playwright_instance = await async_playwright().start()

            browser = await playwright_instance.chromium.launch(headless=False, args=["--remote-debugging-port=9222"])
            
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