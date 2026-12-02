
import os
import glob
import time
import json
import re

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.5-flash-lite"


def load_kb():
    entries = []

    for path in sorted(glob.glob("kb/*")):
        with open(path, encoding="utf-8") as file:
            text = file.read()

        for entry in text.split("\n\n"):
            entry = entry.strip()

            if entry:
                entries.append(entry)

    return entries


def get_words(text):
    """Convert text into simple lowercase words."""
    return set(re.findall(r"[a-zA-Z0-9]+", text.lower()))


def retrieve(question, kb, limit=3):
    """Find the knowledge base entries most related to the question."""

    question_words = get_words(question)
    scored_entries = []

    for entry in kb:
        entry_words = get_words(entry)

        # Count how many words overlap.
        score = len(question_words & entry_words)

        scored_entries.append((score, entry))

    # Sort entries from highest score to lowest.
    scored_entries.sort(key=lambda item: item[0], reverse=True)

    # Keep only entries with a matching word.
    relevant = [
        entry for score, entry in scored_entries
        if score > 0
    ]

    return relevant[:limit]


def call_llm(system, question):
    response = client.models.generate_content(
        model=MODEL,
        contents=question,
        config=types.GenerateContentConfig(
            system_instruction=system
        )
    )

    answer_text = response.text or ""

    input_tokens = response.usage_metadata.prompt_token_count
    output_tokens = response.usage_metadata.candidates_token_count

    return answer_text, input_tokens, output_tokens


def answer(question):
    kb = load_kb()

    # Retrieve only the relevant information.
    relevant_entries = retrieve(question, kb)

    relevant_text = "\n\n".join(relevant_entries)

    system_prompt = f"""
    You are Brew Buddy, the friendly assistant for Daily Brew coffee.

    Answer only using the information provided below.
    If the information is missing, say you are not sure and
    offer to connect the customer to support.

    Never give medical advice.
    For questions about opened cold brew storage, always state both:
keep it refrigerated at 2–6°C, and finish it within 7 days after opening.
Do not omit either detail.

    KNOWLEDGE BASE:
    {relevant_text}
    """

    start = time.time()

    text, tok_in, tok_out = call_llm(
        system_prompt,
        question
    )

    return {
        "question": question,
        "answer": text,
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "latency_s": round(time.time() - start, 2),
        "retrieved_entries": len(relevant_entries)
    }


if __name__ == "__main__":

    with open("eval/questions.txt", encoding="utf-8") as file:
        questions = [
            q.strip()
            for q in file
            if q.strip()
        ]

    results = [answer(q) for q in questions]

    with open("results_improved.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=2, ensure_ascii=False)

    print("Improved assistant completed:", len(results), "questions")
    print("Results saved in results_improved.json")
