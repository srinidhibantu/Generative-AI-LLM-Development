
import streamlit as st
import requests
import os

# Page configuration
st.set_page_config(
    page_title="AI Writing Assistant",
    page_icon="✍️",
    layout="centered"
)

# App title
st.title("✍️ AI Writing Assistant")
st.write(
    "Generate emails, blogs, social media posts and more "
    "using Generative AI."
)

# API configuration
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("Google API key not found. Please configure GOOGLE_API_KEY.")
    st.stop()

# Writing options
st.subheader("Create Your Content")

writing_type = st.selectbox(
    "Select Writing Type",
    [
        "Blog Post",
        "Professional Email",
        "Social Media Post",
        "Essay",
        "Product Description",
        "Story"
    ]
)

topic = st.text_area(
    "Enter your topic or instructions",
    placeholder="Example: Write about the benefits of Artificial Intelligence..."
)

tone = st.selectbox(
    "Choose Writing Tone",
    ["Professional", "Friendly", "Formal", "Creative", "Simple"]
)

length = st.selectbox(
    "Choose Content Length",
    ["Short", "Medium", "Long"]
)

# Generate content
if st.button("Generate Content"):
    if not topic.strip():
        st.warning("Please enter a topic or instructions.")

    else:
        prompt = f"""
        You are an expert AI Writing Assistant.

        Create the following content:
        Writing Type: {writing_type}
        Topic: {topic}
        Tone: {tone}
        Length: {length}

        Write clear, useful, and well-structured content.
        """

        url = (
            "https://generativelanguage.googleapis.com/"
            "v1beta/models/gemini-3.5-flash-lite:generateContent"
        )

        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt}
                    ]
                }
            ]
        }

        with st.spinner("Generating content..."):
            try:
                response = requests.post(
                    url,
                    headers={"x-goog-api-key": api_key},
                    json=payload,
                    timeout=60
                )

                response.raise_for_status()
                result = response.json()

                generated_text = (
                    result["candidates"][0]["content"]["parts"][0]["text"]
                )

                st.subheader("Generated Content")
                st.write(generated_text)

            except Exception as e:
                st.error(f"Error generating content: {e}")
