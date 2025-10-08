import nltk
from nltk.corpus import stopwords
import re
#nltk.download('stopwords')

doc = "Machine learning is a method of data analysis that automates model building and makes decisions."

stop_words = set(stopwords.words('english'))

tokens = re.findall(r'\b\w+\b', doc.lower())

filtered_tokens = [word for word in tokens if word not in stop_words]
print("Before Stop Word Removal:", tokens)
print("  ")
print("After Stop Word Removal:", filtered_tokens)
