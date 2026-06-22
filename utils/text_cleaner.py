"""
====================================================
Text Cleaner Module
AI Call Center Assistant

Purpose:
    Clean transcript text before sending it to the AI.

Author:
    Sachin

====================================================
"""

import re


def remove_timestamps(text):
    """
    Remove timestamps such as:
        00:00:10
        [00:00:10]
    """

    text = re.sub(r"\[\d{2}:\d{2}:\d{2}\]", "", text)
    text = re.sub(r"\d{2}:\d{2}:\d{2}", "", text)

    return text


def remove_multiple_spaces(text):
    """
    Replace multiple spaces with a single space.
    """

    return re.sub(r"[ \t]+", " ", text)


def remove_blank_lines(text):
    """
    Remove unnecessary blank lines.
    """

    lines = text.splitlines()

    cleaned_lines = []

    for line in lines:

        line = line.strip()

        if line != "":
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def normalize_quotes(text):
    """
    Replace smart quotes with standard quotes.
    """

    text = text.replace("“", '"')
    text = text.replace("”", '"')
    text = text.replace("’", "'")

    return text


def normalize_hyphen(text):
    """
    Replace long dash with normal dash.
    """

    text = text.replace("–", "-")
    text = text.replace("—", "-")

    return text


def remove_special_characters(text):
    """
    Remove unwanted special characters while
    keeping punctuation.
    """

    text = re.sub(r"[^\w\s.,?!:;@#%&()\-'/]", "", text)

    return text


def normalize_newlines(text):
    """
    Ensure only one newline exists between lines.
    """

    return re.sub(r"\n{2,}", "\n", text)


def clean_text(text):
    """
    Master cleaning function.

    Order matters.
    """

    text = remove_timestamps(text)

    text = normalize_quotes(text)

    text = normalize_hyphen(text)

    text = remove_blank_lines(text)

    text = remove_multiple_spaces(text)

    text = remove_special_characters(text)

    text = normalize_newlines(text)

    return text.strip()


###########################################################
#
# Transcript Statistics
#
###########################################################

def count_characters(text):

    return len(text)


def count_words(text):

    return len(text.split())


def count_lines(text):

    return len(text.splitlines())


def count_sentences(text):

    sentences = re.split(r"[.!?]", text)

    sentences = [s for s in sentences if s.strip()]

    return len(sentences)


def get_statistics(text):

    return {

        "characters": count_characters(text),

        "words": count_words(text),

        "lines": count_lines(text),

        "sentences": count_sentences(text)

    }


###########################################################
#
# Testing
#
###########################################################

if __name__ == "__main__":

    sample = """

00:00:01 Agent: Hello.

00:00:05 Customer:      Hi

00:00:08 Agent:
How      may      I help you?

00:00:15 Customer:

I ordered a laptop.

00:00:25 Agent:

Shipment delayed because of weather.

"""

    cleaned = clean_text(sample)

    print("-------------")

    print(cleaned)

    print("-------------")

    print(get_statistics(cleaned))