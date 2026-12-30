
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
    "Generate blogs, emails, code explanations, "
    "social media posts and more using Generative AI."
)

# API configuration
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error(
        "Google API key not found. "
        "Please configure GOOGLE_API_KEY."
    )
    st.stop()

# Writing options
st.subheader("Create Your Content")

writing_type = st.selectbox(
    "Select Writing Type",
    [
        "Blog Post",
        "Professional Email",
        "Social Media Post",
        "Code Explanation",
        "Essay",
        "Product Description",
        "Story"
    ]
)

topic = st.text_area(
    "Enter your topic, instructions, or code",
    placeholder=(
        "Example: Explain the benefits of Artificial Intelligence "
        "or paste your code here..."
    ),
    height=150
)

tone = st.selectbox(
    "Choose Writing Tone",
    [
        "Professional",
        "Friendly",
        "Formal",
        "Creative",
        "Simple"
    ]
)

length = st.selectbox(
    "Choose Content Length",
    ["Short", "Medium", "Long"]
)

# Temperature control
st.subheader("Advanced Settings")

temperature = st.slider(
    "Creativity (Temperature)",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.1,
    help="Lower values give more focused answers. Higher values allow more creativity."
)

# Output formatting
output_format = st.selectbox(
    "Choose Output Format",
    [
        "Plain Text",
        "Markdown",
        "Bullet Points",
        "Numbered List"
    ]
)

# Generate content
if st.button("Generate Content", type="primary"):

    if not topic.strip():
        st.warning("Please enter a topic or instructions.")

    else:
        prompt = f"""
You are an expert AI Writing Assistant.

Create the following content:

Writing Type: {writing_type}
Topic or Instructions: {topic}
Tone: {tone}
Content Length: {length}
Output Format: {output_format}

Instructions:
- Generate clear, accurate, and useful content.
- Follow the selected writing type and tone.
- Follow the requested content length.
- Format the response according to the selected output format.
- Avoid unnecessary information.
- For Code Explanation, explain the code in simple steps.
- If code is provided, explain its purpose and functionality.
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
            ],
            "generationConfig": {
                "temperature": temperature
            }
        }

        with st.spinner("Generating content..."):

            try:
                response = requests.post(
                    url,
                    headers={
                        "x-goog-api-key": api_key,
                        "Content-Type": "application/json"
                    },
                    json=payload,
                    timeout=60
                )

                response.raise_for_status()
                result = response.json()

                generated_text = (
                    result["candidates"][0]
                    ["content"]["parts"][0]["text"]
                )

                if generated_text.strip():
                    st.subheader("Generated Content")
                    st.markdown(generated_text)

                    st.download_button(
                        label="Download Content",
                        data=generated_text,
                        file_name="generated_content.txt",
                        mime="text/plain"
                    )
                else:
                    st.warning("No content was generated. Please try again.")

            except requests.exceptions.HTTPError:
                st.error(
                    f"API Error: {response.status_code}"
                )
                st.write(response.text)

            except requests.exceptions.RequestException as e:
                st.error(f"Network Error: {e}")

            except (KeyError, IndexError, TypeError):
                st.error(
                    "Unable to read the generated response. "
                    "Please try again."
                )

            except Exception as e:
                st.error(f"Unexpected Error: {e}")

# Footer
st.divider()
st.caption("Powered by Google Gemini AI")
