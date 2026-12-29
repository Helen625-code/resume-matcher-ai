# resume-matcher-ai
# Resume Matcher AI

A reproducible AI-powered resume matching project.

## Features

- 300 synthetic candidates
- 60 synthetic job postings
- 1,200 application outcomes
- Reproducible data generation using seed 42
- Automated tests using pytest

## Setup

1. Clone the repository.
2. Create a virtual environment:

   python -m venv .venv

3. Activate it on Windows:

   .venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

5. Generate synthetic data:

   python src/matcher/data_gen.py

6. Run tests:

   $env:PYTHONPATH="src"
   python -m pytest -v
