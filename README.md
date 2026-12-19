Markdown

# Multi-Agent AI Research Studio

A Python-based multi-agent research pipeline built with **LangChain (LCEL)**, **Google Gemini**, **Tavily**, and **BeautifulSoup**—paired with a dark-mode web dashboard (`index.html`).

Give it any research topic and it automates the full workflow: searching the live web, scraping clean page text, drafting a structured report, and reviewing the draft with a built-in critic loop.

---

## How It Works

The system runs through four sequential stages inside `pipeline.py`:

1. **Search Agent (`build_web_search_agent`)**  
   Uses the `web_searcher` tool (powered by `TavilyClient`) to query the live web and gather current titles, URLs, and snippets.
2. **Scraper Agent (`build_web_scraper_agent`)**  
   Uses the `web_scraper` tool (`requests` + `BeautifulSoup`) to pick relevant URLs from the search results, strip scripts/navigation clutter, and extract clean article text.
3. **Writer Chain (`writer_chain`)**  
   An LCEL pipeline (`writer_prompt | llm | StrOutputParser()`) that synthesizes the search results and scraped content into a structured report with an introduction, key findings, conclusion, and source list.
4. **Critic Chain (`critic_chain`)**  
   An LCEL pipeline (`critic_prompt | llm | StrOutputParser()`) that acts as a strict research editor—scoring the draft out of 10, listing strengths and weak spots, and giving a one-line verdict.

---

## Project Structure

```text
multi_agents system/
├── agents.py          # LLM setup, search/scraper agents, writer & critic LCEL chains
├── tools.py           # @tool definitions for web_searcher (Tavily) and web_scraper (BS4)
├── pipeline.py        # Main entry point orchestrating all 4 steps
├── index.html         # Single-file dark-mode dashboard UI
├── .env               # API keys (not committed to Git)
└── README.md          # Project documentation

Prerequisites

    Python 3.10+ (tested on Python 3.13)

    A Google Gemini API key (Google AI Studio)

    A Tavily API key (Tavily)

Installation

    Clone the repository
    Bash

    git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
    cd "multi_agents system"

    Create and activate a virtual environment

    On Windows (PowerShell):
    PowerShell

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1

    On macOS / Linux:
    Bash

    python3 -m venv .venv
    source .venv/bin/activate

    Install dependencies
    Bash

    pip install langchain langchain-core langchain-google-genai langgraph tavily-python beautifulsoup4 requests python-dotenv

.env Setup

Create a .env file in the root directory of the project (next to pipeline.py) and add your API keys:
Code snippet

GOOGLE_API_KEY=your_gemini_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here

(Note: agents.py also checks GEMINI_API_KEY as a fallback if you prefer that variable name. Be sure .env is listed in your .gitignore so you never push your keys to GitHub.)
Running pipeline.py

With your virtual environment active, run:
PowerShell

python pipeline.py

Or on Windows using the py launcher / explicit .venv path:
PowerShell

& ".\.venv\Scripts\python.exe" .\pipeline.py

When prompted:
Plaintext

Enter the topic for research: latest AI agent frameworks

The terminal will walk through all four steps and print:

    Step 1: Search Agent results

    Step 2: Scraped content from relevant URLs

    Step 3: Final structured report from writer_chain

    Step 4: Score, strengths, areas to improve, and verdict from critic_chain

Using the index.html Dashboard

The project includes a standalone, dark-mode web interface (index.html) to visualize the research workflow.

    Open the UI directly in your browser:

    Double-click index.html (or open it with Live Server in VS Code).

    Explore the Dashboard:

        Enter a topic or click one of the preset topic chips.

        Watch the 4-step pipeline tracker animate through Search → Scrape → Write → Review.

        Switch between tabs to inspect the Final Report, Critic Feedback, Raw Research Data, and Pipeline Logs.

        Use the Copy / Export Markdown buttons to save the generated report.

    Connecting index.html to pipeline.py (Optional):

    Click the API / Backend button inside the dashboard for the ready-to-paste FastAPI wrapper if you want the UI to trigger live run_research_pipeline(topic) calls locally.

Troubleshooting

    404 NOT_FOUND on Gemini model: Make sure agents.py uses a model available to your API key (e.g., model="gemini-3.5-flash-lite" with timeout=30).

    Missing API key / hanging on Step 1: Confirm .env is in the same folder as pipeline.py and both keys are non-empty. You can verify them with:
    Bash

    python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('TAVILY:', bool(os.getenv('TAVILY_API_KEY')), 'GOOGLE:', bool(os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')))"

    Tavily AttributeError: Ensure web_searcher uses tavily.search(query=query, max_results=5) and checks isinstance(response, dict) before calling .get("results", []).

Tech Stack

    Language: Python 3.13

    Orchestration & Chains: LangChain (LCEL), LangGraph

    LLM: Google Gemini (gemini-3.5-flash-lite)

    Search & Scraping: Tavily Search API, Requests, BeautifulSoup4

    Frontend UI: HTML5, CSS3, Vanilla JavaScript (index.html)

License

MIT License — feel free to use, modify, and build on this project.


<FollowUp label="Want me to also generate a matching .gitignore and requirements.txt for the repo?" query="Generate a clean .gitignore and requirements.txt file for my multi-agent research pipeline repository."/>
