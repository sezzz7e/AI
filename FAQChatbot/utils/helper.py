import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from utils.constants import ABBREVIATIONS, SYNONYMS

stop_words = set(stopwords.words("english"))

def preprocess(text):
    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))

    words = []
    for word in text.split():
        words.append(ABBREVIATIONS.get(word, word))
    text = " ".join(words)

    words = []
    for word in text.split():
        words.append(SYNONYMS.get(word, word))
    text = " ".join(words)

    tokens = word_tokenize(text)
    tokens = [token for token in tokens if token not in stop_words]

    return " ".join(tokens)