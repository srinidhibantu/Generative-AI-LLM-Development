import streamlit as st
import google.generativeai as genai
import os

# Page configuration
st.set_page_config(
    page_title="AI Writing Assistant",
    page_icon="✍️",
    layout="centered"
)

# App title
st.title("✍️ AI Writing Assistant")
st.write("Generate emails, blogs, social media posts and more using Generative AI.")

# API configuration
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("Google API key not found. Please configure GOOGLE_API_KEY.")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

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

        with st.spinner("Generating content..."):
            try:
                response = model.generate_content(prompt)

                st.subheader("Generated Content")
                st.write(response.text)

            except Exception as e:
                st.error(f"Error generating content: {e}")
