from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import search_websites, scrape_website

load_dotenv()

# You can swap to "gemini-3.5-flash-lite" if you want faster/lighter calls
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash", temperature=0.3)


class CriticEvaluation(BaseModel):
    score: int = Field(description="Overall score out of 10 (1 to 10)")
    strengths: str = Field(description="What the report did well")
    improvements: str = Field(description="Specific gaps or things to improve")


def run_search_agent(subject: str) -> list[dict]:
    """Agent 1: Finds top websites for the given subject using Tavily."""
    return search_websites.invoke({"subject": subject})


def run_scraper_agent(search_results: list[dict]) -> str:
    """Agent 2: Scrapes each URL using BeautifulSoup, falling back to Tavily snippets if blocked."""
    combined_data = []
    for item in search_results:
        url = item["url"]
        scraped_text = scrape_website.invoke({"url": url})

        if scraped_text.startswith("Failed to scrape") or scraped_text == "No readable text found.":
            content = f"[Fallback Snippet]: {item['snippet']}"
        else:
            content = scraped_text

        combined_data.append(f"### Source: {item['title']} ({url})\n{content}")

    return "\n\n---\n\n".join(combined_data)


def run_writer_agent(subject: str, scraped_data: str, feedback: str = "") -> str:
    """Agent 3: Formats the scraped data into a structured Markdown report."""
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are an expert technical report writer. Write a clear, well-structured Markdown report "
            "using ONLY the provided research data. Include: Title, Executive Summary, Key Findings "
            "(with subheadings), Conclusion, and Sources."
        ),
        (
            "human",
            "Subject: {subject}\n\nResearch Data:\n{scraped_data}\n\n{feedback_section}"
        ),
    ])

    feedback_section = f"Previous Critic Feedback to fix:\n{feedback}" if feedback else ""
    chain = prompt | llm | StrOutputParser()

    return chain.invoke({
        "subject": subject,
        "scraped_data": scraped_data,
        "feedback_section": feedback_section,
    })


def run_critic_agent(subject: str, report: str) -> CriticEvaluation:
    """Agent 4: Judges the report and scores it out of 10."""
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a strict academic report critic. Evaluate the report on accuracy, structure, "
            "depth, and clarity. Give an honest integer score out of 10."
        ),
        ("human", "Subject: {subject}\n\nReport:\n{report}"),
    ])

    structured_llm = llm.with_structured_output(CriticEvaluation)
    chain = prompt | structured_llm

    return chain.invoke({"subject": subject, "report": report})