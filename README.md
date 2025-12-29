# Financial Agent - Multi-Agent AI System

An intelligent multi-agent system built with the Phi framework that combines web search capabilities with real-time financial analysis. This project demonstrates how specialized AI agents can work together to provide comprehensive information retrieval and financial insights.

## 🎯 Overview

This system leverages the power of multi-agent architecture to handle complex queries that require both web research and financial data analysis. As Krish Naik often emphasizes: **"Understanding the problem domain deeply before building solutions leads to more effective AI systems."** This project embodies that principle by creating specialized agents that excel in their respective domains.

## ✨ Features

- **🔍 Web Search Agent**: Powered by DuckDuckGo, provides real-time web search capabilities with source attribution
- **💰 Financial Agent**: Integrated with YFinance API for comprehensive stock analysis, including:
  - Real-time stock prices
  - Analyst recommendations
  - Company fundamentals
  - Latest company news
- **🎮 Interactive Playground**: Beautiful web-based UI for testing and interacting with agents
- **🤝 Multi-Agent Coordination**: Intelligent routing of queries to the appropriate specialized agent

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Groq API key (get one at [console.groq.com](https://console.groq.com))

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Financial_Agent_AgenticAI
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   PHI_API_KEY=your_phi_api_key_here
   ```

5. **Run the playground**
   ```bash
   python playground.py
   ```

6. **Access the UI**
   
   Open your browser and navigate to: `http://localhost:7777`

## 📖 Usage Examples

### Web Search Queries
- "Recent news about AI developments"
- "What's happening in the tech industry today?"
- "Latest updates on renewable energy"

### Financial Analysis Queries
- "What's the current stock price of Tesla?"
- "Show me analyst recommendations for Apple (AAPL)"
- "Get fundamentals and latest news for Microsoft (MSFT)"
- "Analyze NVDA stock with recommendations and news"

### Combined Queries
The multi-agent system can handle complex queries that require both web search and financial data:
- "Summarize analyst recommendations and share the latest news for NVDA"

## 🏗️ Architecture

The system consists of three main components:

1. **Web Search Agent**: Specialized in retrieving and summarizing information from the web
2. **Financial Agent**: Focused on financial data analysis using YFinance
3. **Multi-Agent Coordinator**: Routes queries to appropriate agents and combines results

## 🛠️ Technology Stack

- **Phi Framework**: Multi-agent orchestration
- **Groq**: High-performance LLM inference (Llama 3.3 70B)
- **YFinance**: Financial data API
- **DuckDuckGo**: Web search
- **FastAPI**: Web framework for playground
- **Uvicorn**: ASGI server

## 📝 Notes

- The system uses `llama-3.3-70b-versatile` model for optimal performance
- Some queries may experience rate limiting with DuckDuckGo - wait a few seconds and retry if needed
- Financial data is fetched in real-time from Yahoo Finance
- All responses include source attribution for transparency

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## 📄 License

This project is open source and available for educational purposes.

---

**Built with ❤️ using Phi Framework and inspired by the teachings of Krish Naik**
