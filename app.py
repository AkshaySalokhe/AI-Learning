from fastapi import FastAPI
from transformers import pipeline

# FastAPI app create
app = FastAPI()

# Load AI model
generator = pipeline(
    "text-generation",
    model="gpt2"
)

# API endpoint
@app.post("/ask-ai")
def ask_ai(data: dict):

    question = data["question"]

    result = generator(
        question,
        max_new_tokens=50
    )

    return {
        "answer": result[0]["generated_text"]
    }