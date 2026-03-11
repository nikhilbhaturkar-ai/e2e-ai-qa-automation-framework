from bs4 import BeautifulSoup

class DOMAnalyzer:

    async def extract_elements(self, page):

        html = await page.content()

        soup = BeautifulSoup(html, "html.parser")

        elements = []

        for button in soup.find_all("button"):
            elements.append({
                "type": "button",
                "text": button.text.strip()
            })

        for input_field in soup.find_all("input"):
            elements.append({
                "type": "input",
                "name": input_field.get("name")
            })

        return elements