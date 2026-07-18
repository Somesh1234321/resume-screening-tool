"""
rank.py
--------
This is the "brain" of the tool. It scores each resume against a job
description and ranks candidates from best match to worst match.

How it works (plain English):
1. TF-IDF turns each piece of text (resumes + job description) into a list
   of numbers. Words that are important and distinctive get a higher number,
   common/unhelpful words get a lower number.
2. Cosine similarity then measures how "close" two lists of numbers are.
   A score of 1.0 = identical match, 0.0 = no overlap at all.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

from preprocess import clean_text


def rank_candidates(df: pd.DataFrame, job_description: str, text_column: str = "cleaned_text"):
    """
    df: dataframe containing candidate resumes (already cleaned)
    job_description: raw text of the job posting
    text_column: which column in df holds the cleaned resume text

    Returns the dataframe sorted by match_score (highest first).
    """
    cleaned_jd = clean_text(job_description)

    # Combine job description + all resumes into one list so TF-IDF
    # learns vocabulary from all of them together (this matters for fairness).
    documents = [cleaned_jd] + df[text_column].tolist()

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    # Row 0 = job description, the rest = resumes
    jd_vector = tfidf_matrix[0:1]
    resume_vectors = tfidf_matrix[1:]

    scores = cosine_similarity(jd_vector, resume_vectors)[0]

    result_df = df.copy()
    result_df["match_score"] = scores
    result_df["match_percent"] = (result_df["match_score"] * 100).round(1)

    result_df = result_df.sort_values(by="match_score", ascending=False).reset_index(drop=True)
    result_df.insert(0, "rank", result_df.index + 1)

    return result_df
