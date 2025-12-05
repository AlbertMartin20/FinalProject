"""
db_utils.py
Database utilities for the Gutenberg Word Frequency Tool.
Author: Thant Zin Aung
Date: 2025-12-04
"""

import sqlite3

DB_NAME = "books.db"


def init_db():
    """
    Create the SQLite database and the word_freq table if they do not exist.
    """
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS word_freq (
            title TEXT,
            word TEXT,
            freq INTEGER
        )
        """
    )
    conn.commit()
    conn.close()


def get_top_words_from_db(title):
    """
    Retrieve the top 10 words and their frequencies for a given title
    from the local database.

    Args:
        title (str): Book title.

    Returns:
        list[tuple[str, int]]: List of (word, freq) pairs.
    """
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        """
        SELECT word, freq FROM word_freq
        WHERE title = ?
        ORDER BY freq DESC
        LIMIT 10
        """,
        (title,),
    )
    rows = cur.fetchall()
    conn.close()
    return rows


def save_top_words_to_db(title, word_freq_list):
    """
    Save the top words for a book title into the database.

    Args:
        title (str): Book title.
        word_freq_list (list[tuple[str, int]]): List of (word, freq) pairs.
    """
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    # Remove previous rows for this title so we don't duplicate data
    cur.execute("DELETE FROM word_freq WHERE title = ?", (title,))

    # Insert new rows
    for word, freq in word_freq_list:
        cur.execute(
            "INSERT INTO word_freq (title, word, freq) VALUES (?, ?, ?)",
            (title, word, freq),
        )

    conn.commit()
    conn.close()
