
# Placement ML - Week 1

Seeded synthetic data for a resume-job matcher. Runs on a laptop CPU with no API keys.

## Setup

1. Clone and open the project:

       git clone https://github.com/MarwaAnwar/placement-ml-week1.git
       cd placement-ml-week1

2. Install the libraries:

       python -m pip install -r requirements.txt

3. Generate the data and run the tests:

       python src/matcher/data_gen.py
       python -m pytest

## Sample output

- candidates: 300
- jobs: 60
- outcomes: 1200

The default seed is 42, so repeated runs give identical files.

## Data

Files are saved in data/synthetic as JSONL. Skill names are intentionally messy (mixed case, extra spaces, aliases).