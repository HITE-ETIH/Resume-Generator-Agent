import streamlit as st
import streamlit.components.v1 as components

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from tavily import TavilyClient

# ===========================
# FRONTEND
# ===========================

st.title("AI Resume Generator")

GOOGLE_API_KEY = st.sidebar.text_input("Google API Key", type="password")
TAVILY_API_KEY = st.sidebar.text_input("Tavily API Key", type="password")

if not GOOGLE_API_KEY:
    st.warning("Please enter your Google API Key.")
    st.stop()

# ===========================
# TOOL
# ===========================

def search_latest_news(query: str):
    """Search latest news using Tavily."""
    client = TavilyClient(api_key=TAVILY_API_KEY)
    return client.search(query)

# ===========================
# MODEL
# ===========================

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,
)

# ===========================
# AGENT
# ===========================

agent = create_agent(
    model=model,
    tools=[search_latest_news]
)

# ===========================
# USER INPUT
# ===========================

user_info = st.text_area(
    "Enter your resume details",
    height=200,
    placeholder="""
Name:
Education:
Skills:
Projects:
Experience:
Achievements:
Certifications:
"""
)

user_photo = st.sidebar.file_uploader(
    "Upload Photo",
    type=["jpg", "jpeg", "png"]
)

# ===========================
# GENERATE
# ===========================

if st.button("Generate Resume"):

    prompt = f"""
You are an expert resume designer.

Create a modern professional resume in HTML.

Rules:
- Return ONLY HTML.
- Include CSS inside <style>.
- Responsive layout.
- Attractive colors.
- Professional typography.
- Modern card design.
- No markdown.
- No explanation.

User Details:

{user_info}
"""

    with st.spinner("Generating Resume..."):

        response = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ]
            }
        )

        html = response["messages"][-1].content

        components.html(
            html,
            height=900,
            scrolling=True,
        )
