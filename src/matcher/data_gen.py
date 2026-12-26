import json
import random
from datetime import datetime, timedelta
from pathlib import Path

# Each skill has messy spellings, like real resumes
SKILLS = {
    "Python": ["Python", "python ", "PYTHON"],
    "SQL": ["SQL", "sql", " Sql"],
    "Node.js": ["Node.js", "NodeJS", "node js"],
    "JavaScript": ["JavaScript", "JS", "javascript "],
    "React": ["React", "ReactJS", "react.js"],
    "Machine Learning": ["Machine Learning", "ML", "machine-learning"],
    "Git": ["Git", "git ", "GIT"],
    "Docker": ["Docker", "docker"],
    "FastAPI": ["FastAPI", "fast api"],
}
CITIES = ["Peshawar", "Mardan", "Islamabad", "Lahore", "Karachi"]
TITLES = ["ML Engineer", "Data Analyst", "Backend Developer", "Frontend Developer"]
START = datetime(2026, 1, 1)


def random_time(rng, first_day, last_day):
    seconds = rng.randrange(first_day * 86400, last_day * 86400)
    return START + timedelta(seconds=seconds)


def generate(seed=42):
    rng = random.Random(seed)
    names = list(SKILLS)

    candidates, real_skills = [], []
    for i in range(1, 301):
        skills = rng.sample(names, rng.randint(2, 6))
        raw = [rng.choice(SKILLS[s]) for s in skills]
        years = rng.randint(0, 10)
        real_skills.append(set(skills))
        candidates.append({
            "candidate_id": f"C{i:03d}",
            "city": rng.choice(CITIES),
            "years_exp": years,
            "raw_skills": raw,
            "resume_text": f"{years} years of experience. Skills: {', '.join(raw)}.",
        })

    jobs, needed, created = [], [], []
    for i in range(1, 61):
        skills = rng.sample(names, 5)
        when = random_time(rng, 0, 150)
        needed.append(set(skills[:3]))
        created.append(when)
        jobs.append({
            "job_id": f"J{i:03d}",
            "title": rng.choice(TITLES),
            "required_skills": skills[:3],
            "preferred_skills": skills[3:],
            "created_at": when.isoformat(),
        })

    outcomes = []
    for pair in rng.sample(range(300 * 60), 1200):
        c, j = divmod(pair, 60)
        match = len(real_skills[c] & needed[j]) / 3
        chance = 0.05 + 0.6 * match + 0.02 * candidates[c]["years_exp"]
        applied = created[j] + timedelta(seconds=rng.randrange(1, 31 * 86400))
        outcomes.append({
            "candidate_id": candidates[c]["candidate_id"],
            "job_id": jobs[j]["job_id"],
            "applied_at": applied.isoformat(),
            "shortlisted": int(rng.random() < chance),
        })

    return candidates, jobs, outcomes


def main():
    folder = Path(__file__).resolve().parents[2] / "data" / "synthetic"
    folder.mkdir(parents=True, exist_ok=True)
    for name, rows in zip(["candidates", "jobs", "outcomes"], generate()):
        with open(folder / f"{name}.jsonl", "w", encoding="utf-8", newline="\n") as f:
            for row in rows:
                f.write(json.dumps(row) + "\n")
        print(f"{name}: {len(rows)}")


if __name__ == "__main__":
    main()