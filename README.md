# Multi-Agent AI Report Writer

An automated multi-agent research and report generation system built with **LangChain**, **Google Gemini**, **Tavily**, **BeautifulSoup**, **FastAPI**, and **Streamlit**.

## Architecture

The application runs a 4-agent pipeline orchestrated in Python:

1. **Search Agent (Tavily):** Searches the web and retrieves the top relevant URLs for a given subject.
2. **Scraper Agent (BeautifulSoup):** Extracts and cleans main article text from each URL (with automatic fallback to Tavily snippets if a site blocks scraping).
3. **Writer Agent (Gemini LLM):** Synthesizes the scraped content into a structured Markdown report.
4. **Critic Agent (Gemini LLM + Pydantic):** Evaluates the report on accuracy, structure, depth, and clarity, assigning a score out of 10 and triggering an automatic revision if the score is below 7.

## Tech Stack

- **AI & Orchestration:** Python, LangChain, Google Gemini (`langchain-google-genai`), Pydantic
- **Web Search & Scraping:** Tavily Search API, BeautifulSoup4, Requests
- **Backend API:** FastAPI, Uvicorn
- **Frontend UI:** Streamlit
##screenshots
<img width="1920" height="1080" alt="Screenshot (1566)" src="https://github.com/user-attachments/assets/c02cc07f-be2c-47df-8b6a-88baeaa2310e" />
<img width="1920" height="1080" alt="Screenshot (1561)" src="https://github.com/user-attachments/assets/b9a75a54-36ed-4ed9-a848-468293640c6a" />
<img width="1920" height="1080" alt="Screenshot (1562)" src="https://github.com/user-attachments/assets/9641be29-e835-40bd-a1d6-d0bcbe9bc7ee" />
<img width="1920" height="1080" alt="Screenshot (1563)" src="https://github.com/user-attachments/assets/bc6a443f-736b-4553-a915-a6b10c51fcc9" />
<img width="1920" height="1080" alt="Screenshot (1564)" src="https://github.com/user-attachments/assets/3a898d9a-5781-4bb5-b9b6-cf9032e62d6d" />
<img width="1920" height="1080" alt="Screenshot (1565)" src="https://github.com/user-attachments/assets/28ced17b-4f7d-493c-b1d3-35fb0625f0c8" />












## Project Structure

```text
multiagent-ai-report-writer/
├── backend/
│   ├── tools.py         # Tavily search & BeautifulSoup scraper tools
│   ├── agents.py        # Search, Scraper, Writer, and Critic agents
│   ├── pipeline.py      # End-to-end 4-agent workflow + revision loop
│   └── server.py        # FastAPI server exposing POST /generate-report
├── app.py               # Streamlit web interface
├── requirements.txt     # Python dependencies
└── .gitignore

















