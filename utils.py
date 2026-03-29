import re
import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt')

def clean_prompt(prompt):
    prompt = prompt.lower()
    prompt = re.sub(r'[^a-zA-Z0-9\s]', '', prompt)
    return prompt

def tokenize_prompt(prompt):
    return word_tokenize(prompt)