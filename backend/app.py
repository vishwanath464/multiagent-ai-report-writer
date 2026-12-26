import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/generate-report"
API_KEY = "my-secret-report-key-123"  # Must match MY_API_KEY in backend/.env

st.set_page_config(page_title="Multi-Agent Report Writer", layout="wide")
st.title("Multi-Agent Report Writer")
st.caption("Tavily Search → BeautifulSoup Scraper → LLM Writer → Critic Agent")

subject = st.text_input("Enter a subject:", placeholder="e.g., Agentic AI in Healthcare")
auto_revise = st.checkbox("Auto-revise once if Critic score is below 7/10", value=True)

if st.button("Generate Report", type="primary") and subject.strip():
    with st.spinner("Running 4-agent pipeline via FastAPI..."):
        try:
            response = requests.post(
                API_URL,
                headers={"X-API-Key": API_KEY},
                json={"subject": subject.strip(), "auto_revise": auto_revise},
                timeout=120,
            )
            data = response.json()

            if response.status_code != 200:
                st.error(f"API Error: {data.get('detail', 'Unknown error')}")
            else:
                # Critic Score & Feedback
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.metric("Critic Score", f"{data['score']} / 10")
                    if data.get("revised"):
                        st.caption("Revised once")
                with col2:
                    st.info(
                        f"**Strengths:** {data['strengths']}\n\n"
                        f"**Improvements:** {data['improvements']}"
                    )

                # Sources
                with st.expander("Sources Used", expanded=False):
                    for src in data.get("sources", []):
                        st.markdown(f"- [{src['title'] or src['url']}]({src['url']})")

                st.divider()

                # Final Report
                st.markdown(data["report"])

                st.download_button(
                    label="Download Report (.md)",
                    data=data["report"],
                    file_name=f"{subject.lower().replace(' ', '_')}_report.md",
                    mime="text/markdown",
                )
        except requests.exceptions.ConnectionError:
            st.error("Cannot connect to FastAPI. Make sure `uvicorn server:app --reload` is running.")
        except Exception as e:
            st.error(f"Error: {e}")