# AI Intern — Take-Home Assignment

Python data cleaning, NLP preprocessing, and API integration project for the AI Intern pre-hiring assessment at TechKraft.

## Objectives

- **Part 1:** Clean noisy helpdesk ticket data, apply basic NLP preprocessing (tokenization, stop-word removal), and generate summary statistics.
- **Part 2:** Fetch posts from a public REST API with proper error handling, logging, and a fallback mechanism.
- **Part 3:** Written answers on prompt engineering, RAG chunking, and AI safety (see `ANSWERS.md`).

## Project Structure

```
TechKraft_AI_Intern_Assignment/
├── data/
│   ├── support_tickets.json      # Raw input data
│   └── cleaned_tickets.json      # Generated output (after running Part 1)
├── task1_nlp_cleaner.py          # Part 1 — Data cleaning & NLP
├── task2_api_client.py           # Part 2 — API client with error handling
├── ANSWERS.md                    # Part 3 — Written responses
├── README.md
├── requirements.txt
└── .gitignore
```

## Prerequisites

- Python 3.8 or higher
- pip

## Setup

1. **Clone the repository:**

   ```bash
   git clone https://github.com/<your-username>/TechKraft_AI_Intern_Assignment.git
   cd TechKraft_AI_Intern_Assignment
   ```

2. **Create and activate a virtual environment:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # Linux / macOS
   # .venv\Scripts\activate         # Windows
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

## Running the Scripts

### Part 1 — Data Cleaning & NLP

```bash
python task1_nlp_cleaner.py
```

**Expected output:**
- Prints total input records, records removed, and valid unique records (6).
- Prints ticket counts per category: Finance: 1, HR: 2, IT: 3.
- Prints the top 5 most frequent keywords.
- Saves cleaned and tokenized records to `data/cleaned_tickets.json`.

### Part 2 — API Client

```bash
python task2_api_client.py
```

**Expected output:**
- Fetches the first 5 posts from JSONPlaceholder API.
- Prints each document's ID, title, content preview, and word count.
- If the API is unreachable, logs a warning and returns 2 fallback documents.

## Assumptions

- The stop-word list includes the assignment's required set plus a few additional common English words to improve keyword relevance.
- HTML tag removal uses a regex pattern that handles standard HTML tags (e.g., `<br>`, `<p>`, `</div>`).
- Fallback documents in Part 2 have manually verified word counts.

