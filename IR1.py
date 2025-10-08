import math
import re
from collections import Counter

# Sample documents
doc1 = "Machine learning is a method of data analysis that automates analytical model building."
doc2 = "Machine learning uses algorithms to parse data, learn from it, and make decisions."

# Stopwords list (minimal)
stopwords = {"is", "a", "of", "that", "and", "to", "from", "it"}

# Tokenizer with stopword removal
def tokenize(text):
    tokens = re.findall(r'\b\w+\b', text.lower())
    return [t for t in tokens if t not in stopwords]

tokens1 = tokenize(doc1)
tokens2 = tokenize(doc2)

# Word frequency vectors
vector1 = Counter(tokens1)
vector2 = Counter(tokens2)

# Union of words
all_words = set(vector1.keys()).union(set(vector2.keys()))

# Build vectors
vec1 = [vector1.get(word, 0) for word in all_words]
vec2 = [vector2.get(word, 0) for word in all_words]

# Cosine similarity
def cosine_similarity(v1, v2):
    dot_prod = sum(x*y for x, y in zip(v1, v2))
    mag1 = math.sqrt(sum(x*x for x in v1))
    mag2 = math.sqrt(sum(x*x for x in v2))
    return dot_prod / (mag1 * mag2)

similarity_score = cosine_similarity(vec1, vec2)
print("Cosine Similarity (Stopwords Removed) =", similarity_score)
