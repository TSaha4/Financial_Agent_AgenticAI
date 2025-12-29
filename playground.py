from phi.agent import Agent
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo
from dotenv import load_dotenv
import os
from phi.playground import Playground, serve_playground_app
from phi.model.groq import Groq
import logging

# ---------- Logging ----------
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# ---------- Env ----------
load_dotenv()
os.environ["PHI_API_KEY"] = os.getenv("PHI_API_KEY")

# ---------- DuckDuckGo wrapper ----------
ddg_tool = DuckDuckGo()

def web_search(query: str, max_results: int = 5):
    """
    Safe shim to avoid:
      - attribute errors
      - schema errors (string vs int)
    """
    max_results = int(max_results)
    logger.debug(f"[DuckDuckGo] query={query} max_results={max_results}")

    # The underlying method exposed by this tool
    return ddg_tool.duckduckgo_search(
        query=query,
        max_results=max_results,
    )

# ---------- Web Search Agent ----------
web_search_agent = Agent(
    name="Web Search Agent",
    role="Search the web for the information",
    model=Groq(id="llama-3.3-70b-versatile", temperature=0.2),

     tools=[web_search],
    instructions=["Search the web using web_search tool.", "Format results clearly."],
    show_tool_calls=True,
    markdown=True,
    stream=False,
    debug_mode=False,
)

# ---------- Financial Agent ----------
financial_agent = Agent(
    name="Finance Agent",
    model=Groq(id="llama-3.3-70b-versatile", temperature=0.1),

    tools=[
        YFinanceTools(
            stock_price=True,
            analyst_recommendations=True,
            stock_fundamentals=True,
            company_news=True,
        )
    ],

    instructions=[
        "Always use YFinanceTools — do not estimate values.",
        "Present results in tables.",
        "Include columns: Analyst | Rating | Price Target | Date.",
        "If data is missing, state 'Not available' instead of guessing."
    ],

    show_tool_calls=True,
    markdown=True,
    debug_mode=True,
    log_run=True,
)

# ---------- Playground ----------
app = Playground(agents=[web_search_agent, financial_agent]).get_app()

if __name__ == "__main__":
    serve_playground_app("playground:app", reload=True)
