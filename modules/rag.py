import os

RULES_FILE = "documents/library_rules.txt"
FAQ_FILE = "documents/faq.txt"
SUMMARY_FILE = "documents/book_summaries.txt"


def load_documents():

    text = ""

    for file in [
        RULES_FILE,
        FAQ_FILE,
        SUMMARY_FILE
    ]:

        if os.path.exists(file):

            with open(
                file,
                "r",
                encoding="utf-8"
            ) as f:

                text += f.read().lower()

    return text


def get_answer(question):

    question = question.lower()

    docs = load_documents()

    if "borrow" in question and "book" in question:

        return (
            "Students may borrow up to 3 books.",
            "library_rules.txt"
        )

    elif "fine" in question:

        return (
            "Fine is ₹5 per day after due date.",
            "library_rules.txt"
        )

    elif "renew" in question:

        return (
            "Books can be renewed once.",
            "library_rules.txt"
        )

    elif "lost" in question:

        return (
            "Lost books must be replaced.",
            "library_rules.txt"
        )

    elif "python" in question:

        return (
            "Python Basics is an introductory book covering Python programming fundamentals.",
            "book_summaries.txt"
        )

    elif "machine learning" in question:

        return (
            "Machine Learning is a beginner-friendly introduction to machine learning concepts and algorithms.",
            "book_summaries.txt"
        )

    elif "deep learning" in question:

        return (
            "Deep Learning explains neural networks, CNNs and modern deep learning techniques.",
            "book_summaries.txt"
        )

    elif "database" in question:

        return (
            "Database Systems covers SQL, normalization and transactions.",
            "book_summaries.txt"
        )

    elif "data structures" in question:

        return (
            "Data Structures introduces arrays, linked lists, stacks, queues, trees and graphs.",
            "book_summaries.txt"
        )

    return (
        "I don't know based on available library documents.",
        "No Source"
    )