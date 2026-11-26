"""Task 1: Data cleaning and basic NLP preprocessing for support tickets."""

import json
import re
from collections import Counter

STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my", "to", "from",
    "or", "can", "how", "what", "after", "a", "an", "in", "of",
    "for", "it", "this", "that", "are", "was", "be", "has", "have",
}


def clean_tickets(tickets):
    """Remove duplicates, invalid queries, and HTML tags from tickets."""
    seen_ids = set()
    cleaned = []

    for ticket in tickets:
        tid = ticket["ticket_id"]

        # Skip duplicates
        if tid in seen_ids:
            continue
        seen_ids.add(tid)

        query = ticket.get("query")

        # Skip invalid queries: None, empty, or whitespace-only
        if not query or not query.strip():
            continue

        # Remove HTML tags and strip whitespace
        query = re.sub(r"<[^>]+>", "", query).strip()

        cleaned_ticket = {**ticket, "query": query}
        cleaned.append(cleaned_ticket)

    return cleaned


def preprocess_text(text):
    """Lowercase, remove punctuation, tokenize, and remove stop words."""
    text = text.lower()
    words = re.findall(r"[a-z0-9]+", text)
    tokens = [w for w in words if w not in STOP_WORDS]
    return tokens


def analyze_tickets(cleaned_tickets):
    """Print category counts and top keywords, save cleaned data to JSON."""
    # Count tickets per category
    category_counts = Counter(t["category"] for t in cleaned_tickets)

    print("Tickets per category:")
    for category, count in sorted(category_counts.items()):
        print(f"  {category}: {count}")

    # Tokenize all queries and count keyword frequencies
    keyword_counter = Counter()
    records_with_tokens = []

    for ticket in cleaned_tickets:
        tokens = preprocess_text(ticket["query"])
        keyword_counter.update(tokens)
        records_with_tokens.append({**ticket, "tokens": tokens})

    print("\nTop 5 keywords:")
    for word, count in keyword_counter.most_common(5):
        print(f"  {word}: {count}")

    # Save cleaned and tokenized records
    output_path = "data/cleaned_tickets.json"
    with open(output_path, "w") as f:
        json.dump(records_with_tokens, f, indent=2)

    print(f"\nSaved {len(records_with_tokens)} cleaned tickets to {output_path}")


if __name__ == "__main__":
    with open("data/support_tickets.json") as f:
        tickets = json.load(f)

    print(f"Total input records: {len(tickets)}")

    cleaned = clean_tickets(tickets)
    removed = len(tickets) - len(cleaned)
    print(f"Records removed (duplicates + invalid): {removed}")
    print(f"Valid unique records: {len(cleaned)}\n")

    analyze_tickets(cleaned)

