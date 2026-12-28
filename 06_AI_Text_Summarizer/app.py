
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Page configuration
st.set_page_config(
    page_title="AI Text Summarizer",
    page_icon="📝",
    layout="centered"
)

# Application title
st.title("📝 AI Text Summarizer")
st.write("Convert long text into short and meaningful summaries using Gemini AI.")

# Check API key
if not api_key:
    st.error("API key not found. Please check your .env file.")
    st.stop()

# Gemini client
client = genai.Client(api_key=api_key)

# Text input
text = st.text_area(
    "Enter your text:",
    height=250,
    placeholder="Paste your text here..."
)

# Summary length
summary_length = st.selectbox(
    "Choose summary length:",
    ["Short", "Medium", "Long"]
)

# Summary generation
if st.button("Generate Summary", type="primary"):

    if not text.strip():
        st.warning("Please enter some text.")

    elif len(text) > 30000:
        st.error("Text is too long. Please enter fewer than 30,000 characters.")

    else:
        length_instructions = {
            "Short": "Write a summary in 2-3 sentences.",
            "Medium": "Write a summary in one paragraph.",
            "Long": "Write a detailed summary in 2-3 paragraphs."
        }

        prompt = f"""
        You are an accurate text summarization assistant.

        Summarize the given text.
        Do not add information that is not present in the original text.
        Preserve the important facts and main ideas.
        {length_instructions[summary_length]}

        Original Text:
        {text}
        """

        try:
            with st.spinner("Generating summary..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                summary = response.text

            if summary:
                st.subheader("Generated Summary")
                st.success(summary)

            else:
                st.warning("No summary was generated. Please try again.")

        except Exception as e:
            st.error(f"Error generating summary: {e}")

# Footer
st.divider()
st.caption("Powered by Google Gemini AI")
