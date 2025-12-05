"""
web_utils.py
Web utilities for downloading Project Gutenberg books.
Author: Thant Zin Aung
Date: 2025-12-04
"""

import urllib.request


def download_book_text(url):
    """
    Download book text from a Project Gutenberg URL using urllib.

    Args:
        url (str): URL of the plain-text book.

    Returns:
        str: Decoded text of the book.

    Raises:
        Exception: If the download fails.
    """
    try:
        with urllib.request.urlopen(url) as response:
            data = response.read()
            return data.decode("utf-8", errors="ignore")
    except Exception as e:
        raise Exception(f"Error downloading book: {e}")
