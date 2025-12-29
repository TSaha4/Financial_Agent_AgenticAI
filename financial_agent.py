# import logging
# logging.basicConfig(level=logging.DEBUG)

from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo

from dotenv import load_dotenv
load_dotenv()


# Web Search Agent #
web_search_agent = Agent(
    name = "Web Search Agent",
    role = "Search the web for the information",
    model = Groq(id="llama-3.3-70b-versatile"),
    tools = [DuckDuckGo()],
    instructions = [
        "Always use the DuckDuckGo tool to search the web",
        "Do not answer from prior knowledge",
        "Never guess or invent facts",
        "Return results as a table with columns: Title | Source | Date | URL",
        "Include at least 3 independent sources",
        "Include clickable URLs for every claim"
    ],
    show_tool_calls = True,
    markdown = True,
    debug_mode=True,
    log_run=True,
)

# Financial Agent #
financial_agent = Agent(
    name = "Finance Agent",
    model = Groq(id="llama-3.3-70b-versatile"),
    tools = [
        YFinanceTools(
            stock_price = True, 
            analyst_recommendations = True, 
            stock_fundamentals = True, 
            company_news = True
        )
    ],
    instructions = [
        "Always use YFinanceTools — do not estimate values",
        "Present results in tables",
        "Include columns: Analyst | Rating | Price Target | Date",
        "If data is missing, state 'Not available' instead of guessing"
    ],
    show_tool_calls = True,
    markdown = True,
    debug_mode=True,
    log_run=True,
)


multi_ai_agent = Agent(
    team = [web_search_agent, financial_agent],
    model = Groq(id="llama-3.3-70b-versatile"),
    instructions = [
        "Always delegate finance tasks to Finance Agent",
        "Always delegate news & web lookup to Web Search Agent",
        "Require sources for every claim",
        "Use tables for all outputs"
    ],
    show_tool_calls = True,
    markdown = True,
    debug_mode=True,
    log_run=True,
)

try:
    multi_ai_agent.print_response(
        "Summarize analyst recommendation and share the latest news for NVDA",
        stream=True
    )
except Exception as e:
    print("ERROR:", e)

    if hasattr(e, "failed_generation"):
        print("\n---- FAILED GENERATION RAW ----\n")
        print(e.failed_generation)

    print("\n---- EXCEPTION DATA ----\n")
    print(getattr(e, "__dict__", {}))