
# ✍️ AI Writing Assistant

An AI-powered writing assistant that helps users generate different types of written content using Generative AI.

## Objective
To develop an AI-powered application that generates high-quality written content based on user input, writing type, tone, and content length.

## Features
- Blog writing
- Professional email writing
- Social media post generation
- Essay writing
- Product descriptions
- Story generation
- Custom topic and prompt support
- Multiple writing tone options
- Short, Medium, and Long content generation
- AI-generated content displayed instantly

## Technologies Used
- Python
- Streamlit
- Google Gemini API
- REST API
- Requests Library

## How It Works
1. Launch the Streamlit application.
2. Select the required writing type.
3. Enter a topic or instructions.
4. Choose the preferred writing tone.
5. Select the content length.
6. Click the **Generate Content** button.
7. The application sends the prompt to the Google Gemini API.
8. The AI-generated content is displayed on the screen.

## Installation and Setup

### 1. Clone the Repository
```bash
git clone https://github.com/srinidhibantu/Generative-AI-LLM-Development.git
```

### 2. Navigate to the Project Folder
```bash
cd Generative-AI-LLM-Development
```

### 3. Install Required Libraries
```bash
pip install streamlit requests
```

### 4. Configure Google Gemini API Key

Create an API key using Google AI Studio:

https://aistudio.google.com/apikey

Set the API key in PowerShell:

```powershell
$env:GOOGLE_API_KEY="YOUR_API_KEY"
```

### 5. Run the Application
```bash
streamlit run 07_AI_Writing_Assistant/app.py
```

## Sample Input

- Writing Type: Blog Post
- Topic: Benefits of Artificial Intelligence
- Tone: Professional
- Length: Short

## Sample Output

The application successfully generates a structured blog post with:
- Title
- Introduction
- Main content sections
- Conclusion

## Project Status

Successfully implemented and tested using the Google Gemini API. The application generates AI-powered content based on the selected writing type, topic, tone, and content length.

## Author
**Srinidhi Bantu**

