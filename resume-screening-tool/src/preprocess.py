"""
preprocess.py
--------------
Cleans raw resume text so it can be compared fairly.

What "cleaning" means here, in plain English:
1. Make everything lowercase (so "Python" and "python" count as the same word)
2. Remove punctuation and numbers (they usually don't help with matching skills)
3. Remove "stopwords" -- common filler words like "the", "and", "is" that
   don't tell us anything about a candidate's skills
"""

import re

# A small built-in stopword list so you don't need to download anything extra.
STOPWORDS = set("""
a an the and or but if while is are was were be been being to of in on at
for with as by this that these those it its from into over under again
further then once here there all any both each few more most other some
such no nor not only own same so than too very can will just don should
now i you he she we they them his her our your their
""".split())


def clean_text(text: str) -> str:
    """
    Takes raw resume text and returns a cleaned version.
    Example:
        "Experienced Python Developer, 3 years!" -> "experienced python developer years"
    """
    if not isinstance(text, str):
        return ""

    # 1. Lowercase everything
    text = text.lower()

    # 2. Remove anything that isn't a letter or a space
    text = re.sub(r"[^a-z\s]", " ", text)

    # 3. Split into words, remove stopwords, join back together
    words = text.split()
    words = [w for w in words if w not in STOPWORDS and len(w) > 1]

    return " ".join(words)


def clean_dataframe(df, text_column: str):
    """
    Applies clean_text() to an entire pandas column of resumes.
    Returns the dataframe with a new 'cleaned_text' column added.
    """
    df = df.copy()
    df["cleaned_text"] = df[text_column].apply(clean_text)
    return df
