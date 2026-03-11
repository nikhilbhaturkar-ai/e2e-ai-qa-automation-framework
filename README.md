# E2E AI QA Automation Framework

A simple end‑to‑end automation framework that uses AI to translate natural language test scenarios into Playwright actions. The project demonstrates how to combine OpenAI/Azure OpenAI for understanding high‑level QA instructions, extract UI elements, and drive a browser session with Playwright.

---

## ✅ Key Features

- **Natural language test scenarios** are interpreted by an AI agent.
- **Playwright-based browser management** supports Chromium with interactive debugging.
- **DOM analysis** extracts buttons and inputs to feed the AI generator.
- **Configurable URLs and credentials** stored in `config/config.py`.
- **Extensible toolset** allowing new actions (`navigate`, `click`, `fill`, `login_bd`, etc.).

---

## 🏗️ Architecture Overview

```
main.py
  └► BrowserManager (playwright)
        └► PlaywrightTools (tool wrappers)
              └► AIAgent (interprets scenarios)
                    └► calls tools to drive the page
```

Supporting modules:

- `agent/ai_agent.py` – core agent that formulates prompts and executes tool calls.
- `agent/dom_analyzer.py` – scrapes current page for inputs and buttons using BeautifulSoup.
- `agent/test_generator.py` – (legacy) uses OpenAI to generate test JSON from elements.
- `automation/browser_manager.py` – boots Playwright and provides a `page` object.
- `mcp_server/playwright_tools.py` – wrappers around common page operations.
- `config/config.py` – environment configuration constants.

---

## 🚀 Getting Started

1. **Clone the repository**
   ```powershell
   git clone <repo-url> d:\Projects\e2e-ai-qa-automation-framework
   cd d:\Projects\e2e-ai-qa-automation-framework
   ```

2. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   - Create a `.env` file or set in your system:
     ```env
     OPENAI_API_KEY=...
     AZURE_OPENAI_KEY=...
     AZURE_OPENAI_ENDPOINT=...
     AZURE_OPENAI_DEPLOYMENT=...
     AZURE_API_VERSION=...
     AZURE_OPENAI_MODEL=gpt-4o-mini
     ```
   - Optionally edit `config/config.py` for target URLs and credentials.

4. **Run the framework**
   ```powershell
   python main.py
   ```
   You'll be prompted to enter a test scenario (plain English).

5. **Example scenario**
   > `Open the BD app and log in` 

   The AI agent will convert it to tool calls and execute them in the browser.

---

## 🛠️ Extending the Framework

- **Add a new tool**
  1. Implement the action in `mcp_server/playwright_tools.py`.
  2. Update the prompt in `agent/ai_agent.py` to mention the new tool and describe its arguments.
  3. Handle the tool name in the `run` method (see existing `if/elif` block).

- **Support new UI element types**
  Modify `agent/dom_analyzer.py` to collect additional selectors/attributes.

- **Switch AI provider or models**
  The agent currently constructs prompts for Azure OpenAI; you can change to OpenAI directly or alter the `prompt` logic in `agent/ai_agent.py`.

---

## 📁 Project Structure

```
.
├── agent
│   ├── ai_agent.py
│   ├── dom_analyzer.py
├── automation
│   └── browser_manager.py
├── config
│   └── config.py
├── mcp_server
│   └── playwright_tools.py
├── main.py
├── requirements.txt
└── README.md  <-- you are here
```

---

## 📦 Dependencies

See `requirements.txt` for required Python packages. Typical contents include:

- `playwright`
- `openai`
- `beautifulsoup4`
- `python-dotenv`

Install them via `pip install -r requirements.txt`.

---

## 📄 License

Specify your license here (e.g. MIT). Otherwise, add a `LICENSE` file.

---

Feel free to fork and adapt this framework for more advanced AI‑driven QA automation! Happy testing! 🚀
