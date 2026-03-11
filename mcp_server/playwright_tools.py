class PlaywrightTools:

    def __init__(self, page):
        self.page = page

    async def navigate(self, url):
        await self.page.goto(url)

    async def click(self, text):
        await self.page.get_by_text(text).click()

    async def fill(self, label, value):
        await self.page.get_by_label(label).fill(value)

    async def switch_frame(self, frame_selector):
        self.frame = self.page.frame_locator(frame_selector)
        return self.frame

    async def verify_text(self, text):
        return await self.page.get_by_text(text).is_visible()
    
    async def login_bd(self):
        frame = self.page.frame_locator("iframe")
        await frame.get_by_placeholder("Username").fill("user")
        await frame.get_by_placeholder("Password").fill("pass")
        await frame.get_by_text("Login").click()