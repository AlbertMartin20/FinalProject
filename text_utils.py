"""
text_utils.py
Text cleaning and word-frequency analysis for Gutenberg books.
Author: Thant Zin Aung
Date: 2025-12-04
"""

import re
from collections import Counter

# A list of common stopwords (pronouns, auxiliaries, etc.) to ignore
STOPWORDS = {
    # pronouns
    "i", "you", "he", "she", "it", "we", "they",
    "me", "him", "her", "us", "them",
    "my", "your", "his", "its", "our", "their",
    "mine", "yours", "hers", "ours", "theirs",

    # articles / determiners
    "a", "an", "the",

    # conjunctions
    "and", "or", "but",

    # prepositions
    "at", "in", "on", "to", "of", "for", "from", "with", "by", "and", "or", "but",
    "if", "as",

    # be / have / do verbs
    "is", "am", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did", "will", "would", "shall", "should", "may", "might", "must",

    # other common function words
    "that", "this", "these", "those",
    "not", "no", "so", "too", "very",
    "all", "any", "some", "such",
    "when", "where", "what", "which", "who", "whom",
    "then", "there", "here",
    "also", "just", "only", "even", "ever", "never",
    "more", "most", "much", "many", "few", "less", "least",
    "once", "again",

    # very generic verbs that often dominate
    "said", "say", "says"
}


def clean_gutenberg_text(raw_text):
    """
    Remove Project Gutenberg header and footer in a simple way.

    Args:
        raw_text (str): Full raw text from Project Gutenberg.

    Returns:
        str: Cleaned text between START and END markers if found.
    """
    start_idx = raw_text.find("*** START")
    end_idx = raw_text.find("*** END")
    if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
        return raw_text[start_idx:end_idx]
    return raw_text


def analyze_text(text):
    """
    Analyze text and return the 10 most frequent non-stopword words,
    after stripping all non-letter characters.
    """
    text = text.lower()
    # Replace everything that is not a letter with spaces so we split on words only
    text = re.sub(r"[^a-z]+", " ", text)
    words = text.split()

    filtered_words = [
        w for w in words
        if w not in STOPWORDS and len(w) > 1
    ]

    counts = Counter(filtered_words)
    return counts.most_common(10)
def extract_title_from_text(text):
    """
    Try to find a line starting with 'Title:' in the Gutenberg text.

    Args:
        text (str): Full raw text.

    Returns:
        str: The detected title, or 'Unknown Title' if not found.
    """
    for line in text.splitlines():
        if line.lower().startswith("title:"):
            return line.split(":", 1)[1].strip()
    return "Unknown Title"
