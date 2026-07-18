"""
main.py
--------
Run this file to screen and rank resumes.

Usage:
    python src/main.py

Edit the DATA_PATH and JOB_DESCRIPTION below to use your own dataset
and job posting.
"""

import os
import pandas as pd
from preprocess import clean_dataframe
from rank import rank_candidates

# ---------- SETTINGS: change these for your own use case ----------

DATA_PATH = "resume-screening-tool/data/Resume.csv"   # path to your dataset (CSV)
TEXT_COLUMN = "Resume_str"             # column in the CSV that holds resume text
OUTPUT_PATH = "output/ranked_candidates.csv"

JOB_DESCRIPTION = """
We are looking for a Python developer with experience in machine learning,
scikit-learn, NLP, and data analysis. Experience with cloud platforms like
AWS is a plus.
"""

# ---------------------------------------------------------------------


def main():
    print("Loading dataset...")
    df = pd.read_csv(DATA_PATH)

    if TEXT_COLUMN not in df.columns:
        raise ValueError(
            f"Column '{TEXT_COLUMN}' not found in dataset. "
            f"Available columns: {list(df.columns)}"
        )

    print("Cleaning resume text...")
    df = clean_dataframe(df, TEXT_COLUMN)

    print("Ranking candidates against job description...")
    ranked = rank_candidates(df, JOB_DESCRIPTION)

    # Only show the useful columns in the terminal
    display_cols = [c for c in ["rank", "candidate_name", "match_percent"] if c in ranked.columns]
    print("\n=== Candidate Ranking ===")
    print(ranked[display_cols].to_string(index=False))

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    ranked.to_csv(OUTPUT_PATH, index=False)
    print(f"\nFull results saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
