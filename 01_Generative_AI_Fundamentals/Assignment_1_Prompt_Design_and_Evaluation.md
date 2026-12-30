# WEEK 1 – ASSIGNMENT 1
## Prompt Design and Evaluation

## Task 1: Basic Generative AI Concepts

### 1. Tokens

Tokens are small units of text that an AI model uses to process language. A token can be a complete word, part of a word, or punctuation.

**Example:** I love AI

### 2. Context Window

A context window is the maximum number of tokens an AI model can process or consider at one time.

**Example:** When we provide a long document to an AI model, its context window determines how much information it can process at once.

### 3. Inference

Inference is the process in which a trained AI model receives user input and generates an output or response.

**Example:** When we ask ChatGPT a question, it generates an answer using inference.

### 4. Hallucinations

Hallucinations occur when an AI model generates incorrect or false information and presents it as if it were correct.

**Example:** An AI model giving a fake author's name for a book that does not exist.

---

## Task 2: Prompt Writing

### 1. Summarization Prompt

"Summarize the given text into 5 simple bullet points. Include only the important information and avoid adding extra details."

### 2. Information Extraction Prompt

"Read the given text and extract the person's name, age, education, and skills. Present the information in a table. If any information is missing, write 'Not Mentioned'."

### 3. Classification Prompt

"Classify the given customer feedback as Positive, Negative, or Neutral. Give one short reason for the classification."

### 4. Question Answering Prompt

"Answer the question using only the information provided in the given passage. If the answer is not available, say 'Information not found in the passage.'"

---

## Task 3: Basic vs Improved Prompt Comparison

### Example 1: Summarization

**Basic Prompt:**

"Summarize this text."

**Improved Prompt:**

"Summarize the given text in 5 bullet points using simple English. Include all important information, avoid repetition, and do not add information that is not present in the original text."

**Comparison:**

The basic prompt gives general instructions, while the improved prompt clearly specifies the summary length, language, format, and accuracy requirements.

### Example 2: Information Extraction

**Basic Prompt:**

"Extract information from this text."

**Improved Prompt:**

"Read the given paragraph and extract the person's name, age, education, and technical skills. Present the extracted information in a table. Do not assume or invent missing details. Write 'Not Mentioned' for unavailable information."

**Comparison:**

The basic prompt does not specify which information to extract. The improved prompt clearly identifies the required fields and output format while preventing incorrect assumptions.

### Example 3: Classification

**Basic Prompt:**

"Classify this feedback."

**Improved Prompt:**

"Read the given customer feedback and classify it as Positive, Negative, or Neutral. Provide one short reason for your classification. Do not include any other category."

**Comparison:**

The basic prompt does not specify the classification categories or output requirements. The improved prompt clearly defines the categories and asks for a short reason, making the result more accurate and consistent.

### Example 4: Question Answering

**Basic Prompt:**

"Answer this question."

**Improved Prompt:**

"Read the given passage and answer the question using only the information provided. Give a clear answer in 2–3 sentences. If the answer is not available in the passage, write 'Information not found in the passage.'"

**Comparison:**

The basic prompt does not provide any restrictions or answer format. The improved prompt specifies the source of information, answer length, and how to handle missing information.

### Example 5: Code Generation

**Basic Prompt:**

"Write a program to add two numbers."

**Improved Prompt:**

"Write a Java program to add two integer numbers entered by the user. Use Scanner for input and display the sum. Include simple comments and explain the code in 2–3 sentences."

**Comparison:**

The basic prompt only asks for a program without specifying the programming language or input method. The improved prompt defines the language, input method, expected output, and explanation requirements.

### Example 6: Creative Writing

**Basic Prompt:**

"Write a story about friendship."

**Improved Prompt:**

"Write a short story about friendship in 150–200 words using simple English. Include two main characters, a small problem, and a positive ending. Give the story a suitable title."

**Comparison:**

The basic prompt gives only a general topic. The improved prompt specifies the word limit, language, characters, story structure, and ending, making the output more focused.

### Example 7: Data Analysis

**Basic Prompt:**

"Analyze this data."

**Improved Prompt:**

"Analyze the given student marks data. Calculate the average marks, identify the highest and lowest marks, and present the results in a simple table. Explain the main findings in 2–3 sentences. Do not assume missing values."

**Comparison:**

The basic prompt does not specify what analysis is required. The improved prompt clearly defines the calculations, output format, and explanation requirements.

### Example 8: Email Writing

**Basic Prompt:**

"Write an email to my professor."

**Improved Prompt:**

"Write a polite and professional email to my professor requesting an extension for an assignment. Use simple English, include a clear subject line, explain the request briefly, and end with a respectful closing. Do not invent personal reasons."

**Comparison:**

The basic prompt does not explain the purpose or tone of the email. The improved prompt specifies the purpose, tone, structure, and content requirements, resulting in a more appropriate email.

### Example 9: Social Media Content

**Basic Prompt:**

"Write an Instagram caption."

**Improved Prompt:**

"Write an engaging Instagram caption about learning new skills. Use simple and positive English, keep it under 50 words, include 3 relevant hashtags, and avoid unnecessary emojis."

**Comparison:**

The basic prompt does not specify the topic, tone, or length. The improved prompt defines the topic, writing style, word limit, and hashtag requirements, making the caption more suitable for social media.

### Example 10: Translation

**Basic Prompt:**

"Translate this text."

**Improved Prompt:**

"Translate the given English paragraph into Telugu. Preserve the original meaning, use simple and natural Telugu, and do not add or remove any information. Keep technical terms in English where necessary."

**Comparison:**

The basic prompt does not specify the target language or translation style. The improved prompt clearly defines the target language, writing style, and meaning-preservation requirements.

---

## Task 4: Prompt Evaluation

### Objective

To compare basic and improved prompts based on their expected output correctness and instruction-following ability.

### Evaluation Method

The basic and improved prompts were compared based on their clarity, output requirements, and ability to guide the AI model. The following results represent a qualitative comparison based on prompt design.

### Evaluation Results

| No. | Prompt Type | Basic Prompt | Improved Prompt |
|---|---|---|---|
| 1 | Summarization | May miss important points or provide a general summary. | Specifies 5 bullet points and includes important information. |
| 2 | Information Extraction | May miss some required information. | Extracts specified fields and marks missing details. |
| 3 | Classification | May give unclear or inconsistent categories. | Uses specified categories and provides a reason. |
| 4 | Question Answering | May provide unrelated or unsupported information. | Answers using only the given passage. |
| 5 | Code Generation | May use an unspecified language or input method. | Specifies Java, Scanner, and a code explanation. |
| 6 | Creative Writing | Story format and length may vary. | Specifies word limit and story structure. |
| 7 | Data Analysis | May not perform the required calculations. | Specifies average, highest, and lowest marks. |
| 8 | Email Writing | May produce a general email without a clear purpose. | Specifies purpose, tone, subject, and structure. |
| 9 | Social Media Content | Caption may not match the expected style or length. | Specifies topic, word limit, and hashtags. |
| 10 | Translation | Target language and style may be unclear. | Specifies Telugu and meaning preservation. |

### Evaluation Discussion

The comparison indicates that improved prompts provide clearer instructions than basic prompts. They specify the required output format, language, length, and other important conditions.

**Correctness:** Improved prompts can help generate more relevant and accurate outputs by providing specific instructions and reducing ambiguity.

**Instruction Following:** Improved prompts make it easier for the AI model to follow the requested format, length, categories, and other constraints.

### Conclusion

The comparison shows that well-structured prompts can improve output quality and instruction following. Clear instructions help the AI model generate more useful and relevant responses.

---

## Task 5: Difference Between Prompting, RAG, and Fine-Tuning

### 1. Prompting

Prompting means giving clear instructions or questions to an already trained AI model to get the required output. It does not change the model's internal parameters.

**Example:** Asking ChatGPT to summarize a paragraph in five bullet points.

### 2. Retrieval-Augmented Generation (RAG)

RAG is a technique that retrieves relevant information from external documents or databases and provides it to the AI model to generate an answer. It helps the model answer questions using additional and updated information.

**Example:** An AI chatbot retrieves information from a college handbook to answer student questions.

### 3. Fine-Tuning

Fine-tuning means training an already pre-trained AI model further using specific datasets. It helps the model learn a particular task, domain, or response style by updating its parameters.

**Example:** Training an AI model with customer-support conversations to improve its customer-support responses.

### Comparison Table

| Feature | Prompting | RAG | Fine-Tuning |
|---|---|---|---|
| Meaning | Giving instructions to the model | Retrieving external information | Further training the model |
| Model Changes | No | No | Yes |
| Main Purpose | Guide the output | Provide additional knowledge | Adapt model behaviour |
| Example | Summarizing text | Answering from college documents | Training a support chatbot |

### Conclusion

Prompting provides instructions to the AI model, RAG provides relevant external information, and fine-tuning adapts the model for specific tasks. All three techniques help improve the usefulness of AI applications. edhi nv nannu notepad lo save cheyyu annav y