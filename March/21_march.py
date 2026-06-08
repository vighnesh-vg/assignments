"""
Assignment copied from: 21_march.pdf

21/03/2026
Assignment Name : Build a Text Cleaner
Description : Write code to remove punctuation, lowercase text, remove
stopwords and test it.

import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk

nltk.download('punkt')
nltk.download('stopwords')

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    filtered_words = [word for word in words if word not in stop_words]

    return " ".join(filtered_words)

sample = "Hey!!! I am sooo happy       !!!"
print(clean_text(sample))

Output Example
happy
"""


# Extracted Python code from the assignment PDF.
import string

from nltk.tokenize import word_tokenize

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    filtered_words = [word for word in words if word not in stop_words]

    return " ".join(filtered_words)

sample = "Hey!!! I am sooo happy       !!!"
print(clean_text(sample))
