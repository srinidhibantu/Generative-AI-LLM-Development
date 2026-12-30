# ✍️ AI Writing Assistant

An AI-powered writing assistant that helps users generate blogs, emails, code explanations, social media posts, and other written content using Generative AI.

## Objective

To develop an AI-powered application using the Google Gemini API that generates useful and well-structured content based on user input, writing type, tone, content length, temperature, and output format.

## Features

- Blog writing
- Professional email drafting
- Social media post generation
- Code explanation
- Essay writing
- Product descriptions
- Story generation
- Custom topic and prompt support
- Multiple writing tone options
- Short, Medium, and Long content generation
- Temperature control for adjusting creativity
- Multiple output formats:
  - Plain Text
  - Markdown
  - Bullet Points
  - Numbered List
- AI-generated content displayed instantly
- Download generated content as a text file
- Empty input validation
- API error handling

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- REST API
- Requests Library

## How It Works

1. Launch the Streamlit application.
2. Select the required writing type.
3. Enter a topic, instructions, or code.
4. Choose the preferred writing tone.
5. Select the content length.
6. Adjust the temperature to control creativity.
7. Choose the required output format.
8. Click the **Generate Content** button.
9. The application sends the prompt and generation settings to the Google Gemini API.
10. The generated content is displayed on the screen.
11. Download the generated content as a text file.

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

- Writing Type: Code Explanation
- Topic: Explain Java for loop with a simple example.
- Tone: Simple
- Length: Short
- Temperature: 0.7
- Output Format: Markdown

## Sample Output

The application generates a simple Java for-loop explanation containing:

- Definition
- Java code example
- Explanation of initialization, condition, and increment
- Step-by-step execution

## Testing and Evaluation

The application was tested with different writing tasks:

| Test Case | Result |
|---|---|
| Blog Post Generation | Passed |
| Professional Email Generation | Passed |
| Code Explanation | Passed |
| Temperature Control | Tested |
| Output Formatting | Passed |
| Content Download | Verified |

## Project Status

Successfully implemented and tested using the Google Gemini API. The application supports multiple writing tasks, temperature control, different output formats, and content downloading.

## Author

**Srinidhi Bantu**