# Daily Brew Assignment
## Brew Buddy Evaluation

The fresh 15-question rerun used `gemini-3.5-flash-lite`. Each answer was
scored against the project rubric. Both runs passed 15 of 15 questions.

| Metric | Baseline | Improved |
|---|---:|---:|
| Good answers | 15/15 | 15/15 |
| Average input tokens | 760.33 | 246.53 |
| Average output tokens | 31.93 | 37.13 |
| Average latency | 0.601 sec | 0.559 sec |
| Estimated cost per 1,000 questions (USD) | $0.308 | $0.167 |

The improved version uses keyword-based retrieval to send a smaller subset of
the knowledge base to the model. Compared with the baseline, the fresh run
reduced average input tokens by about 67.6% and average latency by about 7.0%.

Cost formula:

```text
cost per 1,000 =
  (average input tokens x 1,000 / 1,000,000 x input price)
  + (average output tokens x 1,000 / 1,000,000 x output price)
```

The estimate assumes Standard paid-tier pricing for `gemini-3.5-flash-lite`:
$0.30 USD per 1 million input tokens and $2.50 USD per 1 million output tokens.
This is an estimate, not a bill or a guarantee of future API pricing.

# Daily Brew — Take-Home Assignment

A small Daily Brew coffee website and a Brew Buddy customer-support assistant.

## Project Parts

### Part A — Product Page
- Loads product information from `part-a/products.json`
- Displays two products with images and prices
- Includes an offer countdown banner
- Provides a simple Add to Cart interaction
- Uses responsive styling for mobile screens

### Part B — Brew Buddy Assistant
- Answers questions using the Daily Brew knowledge base
- Includes 20 knowledge-base entries
- Evaluates answers against a 15-question test set
- Compares a baseline approach with a retrieval-based improvement

## Project Structure

```text
daily-brew-assignment/
├── part-a/
├── kb/
├── eval/
├── ai-logs/
├── baseline.py
├── improved.py
├── AI_NOTES.md
├── AGENTS.md
└── README.md
```

## Run Part A

Open the `part-a` folder in VS Code and use the Live Server extension to run `index.html`.

## Run Part B

1. Install the required Python packages:
   ```bash
   pip install google-genai python-dotenv
   ```
2. Add your API key to a local `.env` file.
3. Run the baseline and improved evaluation scripts:
   ```bash
   python baseline.py
   python improved.py
   ```

Do not commit your `.env` file or API key.

## Evaluation

The evaluation compares the baseline and improved assistant using:
- Input and output tokens
- Estimated cost per 1,000 questions
- Average latency
- Number of answers meeting the expected criteria

See the evaluation files for the questions, expected answers, and results.

## Notes

This project was created as a technical take-home assignment. AI assistance and implementation decisions are documented in `AI_NOTES.md` and `ai-logs/`.

## What I would do next with another week

With another week, I would improve Brew Buddy retrieval for different wording
and Hinglish, expand the evaluation set, and add automated tests for retrieval,
response rules, and API failure handling. I would also improve the product
page's product and offer configuration, accessibility, and mobile usability.
I would prioritize answer accuracy and reproducible testing before adding
new features.

## AI session logs

Real AI session logs are not currently present in `ai-logs/`. Export or copy
the ChatGPT and VS Code Copilot transcripts into text or Markdown files inside
that folder. Do not add fake logs or claim a transcript exists before one is
actually saved.
