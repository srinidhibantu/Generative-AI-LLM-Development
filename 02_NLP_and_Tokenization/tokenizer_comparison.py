
# ==========================================
# TOKENIZER COMPARISON PROJECT
# BPE vs WordPiece vs SentencePiece
# ==========================================

from pathlib import Path
from tokenizers import Tokenizer
from tokenizers.models import BPE, WordPiece
from tokenizers.trainers import BpeTrainer, WordPieceTrainer
from tokenizers.pre_tokenizers import Whitespace
import sentencepiece as spm

# 1. Prepare the common text corpus

corpus = [
    "Generative AI creates new content using artificial intelligence.",
    "Natural Language Processing helps computers understand human language.",
    "Large Language Models are trained on large amounts of text data.",
    "Tokenization divides text into smaller units called tokens.",
    "Machine learning allows computers to learn patterns from data.",
    "Deep learning uses neural networks to learn complex patterns.",
    "Transformers use attention mechanisms to process language.",
    "ChatGPT and Gemini are examples of generative AI applications.",
    "Prompt engineering helps users communicate with AI models.",
    "Embeddings represent words as numerical vectors.",
] * 20

corpus_file = Path("corpus.txt")
corpus_file.write_text("\n".join(corpus), encoding="utf-8")

print("Common corpus created successfully!")

# 2. Train BPE Tokenizer

bpe = Tokenizer(BPE(unk_token="[UNK]"))
bpe.pre_tokenizer = Whitespace()

bpe_trainer = BpeTrainer(
    vocab_size=300,
    special_tokens=["[UNK]"]
)

bpe.train([str(corpus_file)], bpe_trainer)
bpe.save("bpe_tokenizer.json")

# 3. Train WordPiece Tokenizer

wordpiece = Tokenizer(WordPiece(unk_token="[UNK]"))
wordpiece.pre_tokenizer = Whitespace()

wordpiece_trainer = WordPieceTrainer(
    vocab_size=300,
    special_tokens=["[UNK]"]
)

wordpiece.train([str(corpus_file)], wordpiece_trainer)
wordpiece.save("wordpiece_tokenizer.json")

# 4. Train SentencePiece Tokenizer

spm.SentencePieceTrainer.train(
    input=str(corpus_file),
    model_prefix="sentencepiece_model",
    vocab_size=100,
    model_type="unigram",
    hard_vocab_limit=False
)

sentencepiece = spm.SentencePieceProcessor(
    model_file="sentencepiece_model.model"
)

# 5. Compare all three tokenizers

test_text = "Generative AI helps computers understand human language."

bpe_tokens = bpe.encode(test_text).tokens
wordpiece_tokens = wordpiece.encode(test_text).tokens
sp_tokens = sentencepiece.encode(test_text, out_type=str)

# 6. Display results

results = []

results.append("TOKENIZER COMPARISON RESULTS")
results.append("=" * 40)

results.append(f"\nOriginal Text: {test_text}")

results.append("\n1. BPE TOKENIZER")
results.append(str(bpe_tokens))
results.append(f"Token Count: {len(bpe_tokens)}")

results.append("\n2. WORDPIECE TOKENIZER")
results.append(str(wordpiece_tokens))
results.append(f"Token Count: {len(wordpiece_tokens)}")

results.append("\n3. SENTENCEPIECE TOKENIZER")
results.append(str(sp_tokens))
results.append(f"Token Count: {len(sp_tokens)}")

results.append("\nCOMPARISON COMPLETED!")

output = "\n".join(results)

print("\n" + output)

# 7. Save results

Path("comparison_results.txt").write_text(
    output,
    encoding="utf-8"
)

print("\nResults saved in comparison_results.txt")
