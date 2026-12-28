# AI Text Summarizer

## Project Overview

AI Text Summarizer is a mini project developed using Python, Streamlit, and Google Gemini AI. It converts long text into short and meaningful summaries while preserving important information.

## Live Demo

Try the deployed application here:

[Click here to use AI Text Summarizer](https://generative-ai-llm-development-hapan9ivjhhqnd75locger.streamlit.app/)

## Features

- Generates Short, Medium, and Long summaries.
- Uses Google Gemini AI for text summarization.
- Simple and user-friendly interface.
- Checks for empty input.
- Handles long text input.

## Technologies Used

- Python
- Streamlit
- Google Gemini AI
- Google GenAI SDK
- python-dotenv

## Project Structure

```text
06_AI_Text_Summarizer/
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Setup

### 1. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 2. Configure API Key

Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

**Note:** Never upload your `.env` file or expose your API key on GitHub.

### 3. Run the Application

```bash
streamlit run app.py
```

## Testing and Evaluation

The application was tested with five different topics:

1. Artificial Intelligence
2. Online Education
3. Climate Change
4. Physical Exercise
5. Cloud Computing

Each summary was manually evaluated using four criteria:

- Factual Accuracy: 5/5
- Preservation of Main Points: 5/5
- Clarity: 5/5
- No Additional Information: 5/5

All five test cases received 5/5 in each evaluation criterion.

## Conclusion

This project demonstrates how Generative AI can be used to summarize long text efficiently. It generates summaries of different lengths using Google Gemini AI and provides a simple interface through Streamlit.
