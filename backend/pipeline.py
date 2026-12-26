from agents import (
    run_search_agent,
    run_scraper_agent,
    run_writer_agent,
    run_critic_agent,
)


def run_report_pipeline(subject: str, auto_revise: bool = True) -> dict:
    """Runs the full 4-agent pipeline and returns the final report + critic score."""
    print(f"[1/4] Search Agent: Searching Tavily for '{subject}'...")
    search_results = run_search_agent(subject)

    print(f"[2/4] Scraper Agent: Scraping {len(search_results)} websites...")
    scraped_data = run_scraper_agent(search_results)

    print("[3/4] Writer Agent: Drafting structured report...")
    report = run_writer_agent(subject, scraped_data)

    print("[4/4] Critic Agent: Evaluating report...")
    evaluation = run_critic_agent(subject, report)
    revised = False

    if auto_revise and evaluation.score < 7:
        print(f"      Score was {evaluation.score}/10. Revising report once...")
        report = run_writer_agent(subject, scraped_data, feedback=evaluation.improvements)
        evaluation = run_critic_agent(subject, report)
        revised = True

    return {
        "subject": subject,
        "sources": [{"title": r["title"], "url": r["url"]} for r in search_results],
        "report": report,
        "score": evaluation.score,
        "strengths": evaluation.strengths,
        "improvements": evaluation.improvements,
        "revised": revised,
    }


if __name__ == "__main__":
    result = run_report_pipeline("Applications of Agentic AI in Healthcare")
    print("\n" + "=" * 50)
    print(f"CRITIC SCORE: {result['score']} / 10 (Revised: {result['revised']})")
    print(f"STRENGTHS: {result['strengths']}")
    print(f"IMPROVEMENTS: {result['improvements']}")
    print("=" * 50)
    print("\nREPORT PREVIEW:\n")
    print(result["report"][:800], "...\n")