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


## screenshots
<img width="1920" height="1080" alt="Screenshot (1566)" src="https://github.com/user-attachments/assets/adac0e29-b35b-4091-852c-38f40af25c1f" />
<img width="1920" height="1080" alt="Screenshot (1561)" src="https://github.com/user-attachments/assets/2730372e-c44b-4e19-9703-1aad42b4e736" />
<img width="1920" height="1080" alt="Screenshot (1562)" src="https://github.com/user-attachments/assets/3790434f-d9e8-41a3-856d-ddd9e83a7aec" />
<img width="1920" height="1080" alt="Screenshot (1563)" src="https://github.com/user-attachments/assets/862d09b9-6e33-4d62-a316-6e24b986db1e" />
<img width="1920" height="1080" alt="Screenshot (1564)" src="https://github.com/user-attachments/assets/22b89dd7-34af-4dd8-ac84-f26d8d8f1da9" />

<img width="1920" height="1080" alt="Screenshot (1565)" src="https://github.com/user-attachments/assets/89956298-70d0-4af5-b37d-deb54a12b649" />










