# AI Notes

## AI mistakes or limitations observed

1. An initially suggested model name was unavailable in my API setup, so I changed the scripts to use `gemini-3.5-flash-lite`.
2. The keyword-based retrieval approach can miss relevant information when a question uses different wording or another language. I tested English and Hinglish questions in the evaluation set.
3. An improved-version answer about opened cold brew initially omitted the required refrigeration temperature (2–6°C), even though it stated the 7-day limit. I added a prompt rule that requires both the 2–6°C temperature and the 7-day limit.

## My own implementation decision

I chose simple keyword-overlap retrieval that sends up to three relevant knowledge-base entries to the model. This was easy to understand and compare against the baseline, and it reduced input-token usage in my evaluation. I kept the health-safety guidance in the knowledge base and included medical questions in the evaluation set.