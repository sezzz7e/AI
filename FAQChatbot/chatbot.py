import time
import nltk
import pandas as pd

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from utils.helper import preprocess
from utils.constants import (
    CONFIDENCE_THRESHOLD,
    SUGGESTED_TOPICS,
)

# ==========================
# Download NLTK Resources
# ==========================

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

print("=" * 50)
print("Loading AI FAQ Chatbot...")
print("=" * 50)

# ==========================
# Load Dataset
# ==========================

df = pd.read_csv("faq.csv")

questions = df["Question"].fillna("").astype(str)
answers = df["Answer"].fillna("").astype(str)

print(f"Loaded {len(df)} FAQs")

# ==========================
# Load AI Model
# ==========================

print("Loading Sentence Transformer...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Model Loaded Successfully!")

# ==========================
# Conversation Memory
# ==========================

conversation_memory = []

# ==========================
# Preprocess Questions
# ==========================

processed_questions = [
    preprocess(question)
    for question in questions
]

print("Questions Preprocessed")

# ==========================
# Generate Embeddings
# ==========================

print("Generating Embeddings...")

question_embeddings = model.encode(
    processed_questions,
    convert_to_numpy=True,
    show_progress_bar=True
)

print("Embeddings Ready!")

# ==========================
# Semantic Search
# ==========================

def semantic_search(question):

    cleaned_question = preprocess(question)

    query_embedding = model.encode(
        [cleaned_question],
        convert_to_numpy=True
    )

    similarities = cosine_similarity(
        query_embedding,
        question_embeddings
    )[0]

    best_index = similarities.argmax()

    best_score = similarities[best_index]

    return best_index, best_score


# ==========================
# Get Response
# ==========================

def get_response(question):

    global conversation_memory

    start = time.time()

    if not question.strip():

        return {
            "answer": "Please enter a question.",
            "confidence": 0,
            "status": "Empty",
            "response_time": round(time.time() - start, 3)
        }

    index, score = semantic_search(question)

    confidence = round(score * 100, 2)

    if score < CONFIDENCE_THRESHOLD:

        suggestions = "\n".join(
            f"• {topic}"
            for topic in SUGGESTED_TOPICS[:8]
        )

        return {
            "answer": f"""❌ Sorry, I couldn't find a suitable answer.

Try asking about:

{suggestions}
""",
            "confidence": confidence,
            "status": "Low",
            "response_time": round(time.time() - start, 3)
        }

    answer = answers.iloc[index]

    conversation_memory.append({
        "question": question,
        "answer": answer
    })

    if len(conversation_memory) > 5:
        conversation_memory.pop(0)

    return {
        "answer": answer,
        "confidence": confidence,
        "status": "Success",
        "response_time": round(time.time() - start, 3)
    }


# ==========================
# Conversation Memory
# ==========================

def get_memory():

    return conversation_memory