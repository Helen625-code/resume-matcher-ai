
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path


SEED = 42
BASE_DATE = datetime(2026, 1, 1, tzinfo=timezone.utc)

CITIES = ["Skardu", "Islamabad", "Lahore", "Karachi", "Gilgit", "Peshawar"]

SKILLS = [
    "Python", "python ", "SQL", "Machine Learning",
    "Deep Learning", "Java", "JavaScript", "Node.js",
    "NodeJS", "React", "FastAPI", "Docker", "AWS",
    "TensorFlow", "PyTorch", "Data Analysis", "Git"
]

JOBS = [
    ("AI Engineer", ["Python", "Machine Learning"], ["PyTorch", "SQL"]),
    ("Data Analyst", ["SQL", "Data Analysis"], ["Python", "Excel"]),
    ("Backend Developer", ["Python", "FastAPI"], ["Docker", "AWS"]),
    ("Frontend Developer", ["JavaScript", "React"], ["Node.js", "Git"]),
    ("ML Engineer", ["Python", "Deep Learning"], ["TensorFlow", "PyTorch"]),
    ("Software Engineer", ["Python", "Git"], ["Java", "Docker"]),
]


def generate_data(seed=SEED):
    rng = random.Random(seed)

    candidates = []

    for i in range(300):
        experience = rng.choices(
            [0, 1, 2, 3, 4, 5, 6, 7],
            weights=[30, 20, 15, 12, 9, 6, 5, 3]
        )[0]

        skill_count = rng.randint(1, 6)
        skills = rng.sample(SKILLS, skill_count)

        candidates.append({
            "candidate_id": f"C{i + 1:03d}",
            "city": rng.choice(CITIES),
            "years_exp": experience,
            "raw_skills": skills,
            "resume_text": (
                f"Candidate with {experience} years of experience. "
                f"Skills include {', '.join(skills)}."
            )
        })

    jobs = []

    for i in range(60):
        title, required, preferred = rng.choice(JOBS)

        created_days = rng.randint(0, 179)

        jobs.append({
            "job_id": f"J{i + 1:03d}",
            "title": title,
            "required_skills": required,
            "preferred_skills": preferred,
            "created_at": (
                BASE_DATE + timedelta(days=created_days)
            ).isoformat()
        })

    outcomes = []

    pairs = [
        (c["candidate_id"], j["job_id"])
        for c in candidates
        for j in jobs
    ]

    selected_pairs = rng.sample(pairs, 1200)

    for candidate_id, job_id in selected_pairs:
        applied_days = rng.randint(0, 179)

        outcomes.append({
            "candidate_id": candidate_id,
            "job_id": job_id,
            "applied_at": (
                BASE_DATE + timedelta(days=applied_days)
            ).isoformat(),
            "shortlisted": rng.choices([0, 1], weights=[70, 30])[0]
        })

    return candidates, jobs, outcomes


def save_jsonl(records, filename):
    with open(filename, "w", encoding="utf-8", newline="\n") as file:
        for record in records:
            file.write(
                json.dumps(record, sort_keys=True, ensure_ascii=False)
                + "\n"
            )


def main():
    candidates, jobs, outcomes = generate_data()

    output_dir = Path("data/synthetic")
    output_dir.mkdir(parents=True, exist_ok=True)

    save_jsonl(candidates, output_dir / "candidates.jsonl")
    save_jsonl(jobs, output_dir / "jobs.jsonl")
    save_jsonl(outcomes, output_dir / "outcomes.jsonl")

    print("Synthetic data generated successfully!")
    print(f"Candidates: {len(candidates)}")
    print(f"Jobs: {len(jobs)}")
    print(f"Application outcomes: {len(outcomes)}")


if __name__ == "__main__":
    main()
