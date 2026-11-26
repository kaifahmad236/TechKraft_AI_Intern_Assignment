"""Task 2: Fetch posts from a public API with error handling and fallback."""

import logging
import requests

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

API_URL = "https://jsonplaceholder.typicode.com/posts"

FALLBACK_DOCS = [
    {
        "doc_id": 1,
        "title": "Fallback: Introduction to AI",
        "content": "Artificial intelligence is transforming how industries operate worldwide.",
        "word_count": 8,
    },
    {
        "doc_id": 2,
        "title": "Fallback: Python for Data Science",
        "content": "Python provides powerful libraries for data analysis and visualization.",
        "word_count": 9,
    },
]


def transform_post(post):
    """Transform a raw API post into the required document format."""
    return {
        "doc_id": post["id"],
        "title": post["title"].strip(),
        "content": post["body"].replace("\n", " ").strip(),
        "word_count": len(post["body"].split()),
    }


def fetch_posts():
    """Fetch first 5 posts from the API, returning fallback docs on failure."""
    logger.info("Fetching posts from %s", API_URL)

    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        posts = response.json()[:5]
        docs = [transform_post(p) for p in posts]
        logger.info("Successfully fetched %d posts", len(docs))
        return docs

    except requests.exceptions.Timeout:
        logger.error("Request timed out")
    except requests.exceptions.ConnectionError:
        logger.error("Connection failed — check network or URL")
    except requests.exceptions.HTTPError as e:
        logger.error("HTTP error: %s", e)
    except requests.exceptions.RequestException as e:
        logger.error("Request failed: %s", e)

    logger.warning("Using fallback documents")
    return FALLBACK_DOCS


if __name__ == "__main__":
    documents = fetch_posts()

    print(f"\n{'=' * 60}")
    print(f"Retrieved {len(documents)} documents:\n")

    for doc in documents:
        print(f"  [{doc['doc_id']}] {doc['title']}")
        print(f"      Content: {doc['content'][:80]}...")
        print(f"      Words: {doc['word_count']}\n")

