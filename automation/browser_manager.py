from playwright.async_api import async_playwright

class BrowserManager:

    async def start(self):
        self.playwright = await async_playwright().start()
        browser = await self.playwright.chromium.launch(
            headless=False
        )
        context = await browser.new_context()
        page = await context.new_page()
        return page