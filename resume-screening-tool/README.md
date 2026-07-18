# Smart Resume Screening & Candidate Ranking Tool

A simple Python tool that automatically screens resumes against a job description
and ranks candidates by how well they match — using TF-IDF text matching and
cosine similarity (no heavy AI models needed to get started).

## How it works

1. **Preprocessing** (`src/preprocess.py`) — cleans resume text: lowercases it,
   removes punctuation/numbers, and strips out common filler words ("the",
   "and", etc.) so only meaningful words remain.
2. **Ranking** (`src/rank.py`) — converts the job description and every resume
   into a set of numbers (TF-IDF vectors), then measures how similar each
   resume is to the job description using cosine similarity. A score closer
   to 100% means a stronger match.
3. **Main script** (`src/main.py`) — loads the dataset, runs the cleaning and
   ranking steps, prints a ranked table, and saves the full results to a CSV.

## Project structure

```
resume-screening-tool/
├── data/
│   └── sample_resumes.csv   # sample dataset (replace with your Kaggle dataset)
├── src/
│   ├── preprocess.py
│   ├── rank.py
│   └── main.py
├── output/                  # ranked results get saved here
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup (in VS Code)

1. Open this folder in VS Code (`File > Open Folder`).
2. Open a terminal in VS Code (`Terminal > New Terminal`).
3. (Recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the tool:
   ```bash
   python src/main.py
   ```

You should see a ranked list of candidates printed in the terminal, and a
full results file saved to `output/ranked_candidates.csv`.

## Using a real Kaggle dataset

1. Go to [Kaggle](https://www.kaggle.com/datasets) and search for a resume
   dataset — e.g. search **"resume dataset"**. A commonly used one is
   "Resume Dataset" by snehaanbhawal, which has a `Resume_str` column
   containing resume text.
2. Download and unzip it into the `data/` folder.
3. Open `src/main.py` and update these two lines near the top to match your
   file and column name:
   ```python
   DATA_PATH = "data/your_dataset.csv"
   TEXT_COLUMN = "Resume_str" 
   ```
4. Update the `JOB_DESCRIPTION` variable with the job posting you want to
   match candidates against.
5. Run `python src/main.py` again.

## Customizing

- **Change the job description**: edit the `JOB_DESCRIPTION` string in
  `src/main.py`.
- **Improve matching quality later**: once this basic version works, you can
  upgrade `rank.py` to use AI embeddings (e.g. the `sentence-transformers`
  library) instead of TF-IDF for smarter semantic matching.

## Uploading to GitHub

1. Create a new empty repository on GitHub (don't initialize it with a
   README — you already have one).
2. In the VS Code terminal, from the project folder, run:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: resume screening tool"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/resume-screening-tool.git
   git push -u origin main
   ```
3. Refresh your GitHub repo page — your project should now be live.

## Next steps / ideas to extend this project

- Support PDF/DOCX resumes directly instead of pre-extracted text (using
  libraries like `pdfplumber` or `python-docx`).
- Add a simple web interface using Streamlit so recruiters can upload
  resumes and a job description through a browser.
- Extract specific skills/keywords and show *why* a candidate scored the
  way they did, not just the final score.
