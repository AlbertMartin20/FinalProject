"""
main.py
Gutenberg Word Frequency Tool (Main GUI).
Author: Thant Zin Aung
Date: 2025-12-04

Description:
Tkinter application that:
- Uses sqlite3 (via db_utils) to store (title, word, frequency) for books.
- Uses urllib (via web_utils) as a WWW API to download books from Project Gutenberg.
- Uses text_utils to clean text and compute the 10 most frequent meaningful words.
"""

import tkinter as tk
from tkinter import messagebox

from db_utils import init_db, get_top_words_from_db, save_top_words_to_db
from text_utils import clean_gutenberg_text, analyze_text, extract_title_from_text
from web_utils import download_book_text


class GutenbergApp:
    """
    Tkinter GUI application for the Project Gutenberg word frequency tool.
    """

    def __init__(self, master):
        """
        Initialize the GUI components.
        """
        self.master = master
        master.title("Gutenberg Word Frequency Tool")

        # Book title section
        self.label_title = tk.Label(master, text="Book Title:")
        self.label_title.grid(row=0, column=0, sticky="w", padx=5, pady=5)

        self.entry_title = tk.Entry(master, width=40)
        self.entry_title.grid(row=0, column=1, padx=5, pady=5)

        self.btn_search_local = tk.Button(
            master,
            text="Search Local DB",
            command=self.search_local
        )
        self.btn_search_local.grid(row=0, column=2, padx=5, pady=5)

        # URL section
        self.label_url = tk.Label(master, text="Gutenberg URL:")
        self.label_url.grid(row=1, column=0, sticky="w", padx=5, pady=5)

        self.entry_url = tk.Entry(master, width=40)
        self.entry_url.grid(row=1, column=1, padx=5, pady=5)

        self.btn_fetch_web = tk.Button(
            master,
            text="Fetch from Web & Save",
            command=self.fetch_from_web
        )
        self.btn_fetch_web.grid(row=1, column=2, padx=5, pady=5)

        # Result display
        self.label_result = tk.Label(master, text="Top 10 Words:")
        self.label_result.grid(row=2, column=0, sticky="nw", padx=5, pady=5)

        self.text_output = tk.Text(master, width=60, height=15)
        self.text_output.grid(row=2, column=1, columnspan=2, padx=5, pady=5)

    def clear_output(self):
        """
        Clear the text output box.
        """
        self.text_output.delete("1.0", tk.END)

    def display_words(self, title, word_freq_list):
        """
        Display the title and top words in the text output box.

        Args:
            title (str): Book title.
            word_freq_list (list[tuple[str, int]]): List of (word, freq) pairs.
        """
        self.clear_output()
        if not word_freq_list:
            self.text_output.insert(tk.END, "No word frequency data found.\n")
            return

        self.text_output.insert(tk.END, f"Title: {title}\n\n")
        self.text_output.insert(tk.END, "Word\tFrequency\n")
        self.text_output.insert(tk.END, "---------------------\n")
        for word, freq in word_freq_list:
            self.text_output.insert(tk.END, f"{word}\t{freq}\n")

    def search_local(self):
        """
        Callback for the 'Search Local DB' button.
        Looks for the title in the local database and displays top 10 words.
        """
        title = self.entry_title.get().strip()
        if not title:
            messagebox.showwarning("Warning", "Please enter a book title.")
            return

        word_freq_list = get_top_words_from_db(title)
        if not word_freq_list:
            self.clear_output()
            self.text_output.insert(
                tk.END,
                "Book not found in local database.\n"
                "If you have the Project Gutenberg URL, paste it below\n"
                "and click 'Fetch from Web & Save'.\n"
            )
        else:
            self.display_words(title, word_freq_list)

    def fetch_from_web(self):
        """
        Callback for the 'Fetch from Web & Save' button.
        Downloads the book, analyzes it, saves results to the database,
        and displays the top 10 words.
        """
        url = self.entry_url.get().strip()
        if not url:
            messagebox.showwarning("Warning", "Please enter a Project Gutenberg URL.")
            return

        try:
            raw_text = download_book_text(url)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.clear_output()
            self.text_output.insert(tk.END, "Book was not found.\n")
            return

        if not raw_text:
            self.clear_output()
            self.text_output.insert(tk.END, "Book was not found.\n")
            return

        # Clean and analyze text
        cleaned = clean_gutenberg_text(raw_text)
        top_words = analyze_text(cleaned)

        if not top_words:
            self.clear_output()
            self.text_output.insert(tk.END, "Could not analyze book text.\n")
            return

        # Determine title to store:
        detected_title = extract_title_from_text(raw_text)
        entry_title = self.entry_title.get().strip()
        if entry_title:
            title_to_use = entry_title
        else:
            title_to_use = detected_title if detected_title != "Unknown Title" else url

        # Save to DB
        save_top_words_to_db(title_to_use, top_words)

        # Show on screen
        self.display_words(title_to_use, top_words)
        messagebox.showinfo(
            "Success",
            "Book analyzed and saved to the local database."
        )


if __name__ == "__main__":
    # Initialize the database before starting the GUI
    init_db()

    root = tk.Tk()
    app = GutenbergApp(root)
    root.mainloop()
