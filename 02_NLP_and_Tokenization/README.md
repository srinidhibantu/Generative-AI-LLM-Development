# Tokenizer Comparison: BPE vs WordPiece vs SentencePiece

## Project Overview
This project compares three popular tokenization approaches used in Natural Language Processing (NLP).

## Tokenizers Used
1. BPE (Byte Pair Encoding)
2. WordPiece
3. SentencePiece (Unigram model)

## Technologies Used
- Python 3.13
- Hugging Face Tokenizers
- SentencePiece

## Dataset
A common text corpus containing 200 sentences related to Artificial Intelligence and NLP.

## Implementation
- Created a common text corpus.
- Trained BPE tokenizer.
- Trained WordPiece tokenizer.
- Trained SentencePiece tokenizer.
- Compared token counts using the same input text.

## Sample Results

| Tokenizer | Token Count |
|---|---:|
| BPE | 8 |
| WordPiece | 8 |
| SentencePiece | 28 |

## Conclusion
BPE and WordPiece produced 8 tokens, while SentencePiece Unigram produced 28 tokens for the selected sample text.

Token counts depend on the tokenizer model, training corpus, and vocabulary size.
