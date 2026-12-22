from pathlib import Path
from src.matcher.data_gen import gen_candidates, gen_jobs, gen_outcomes, generate_dataset

def test_counts():
    c = gen_candidates(300)
    j = gen_jobs(60)
    o = gen_outcomes(c, j, 1200)
    assert len(c) == 300
    assert len(j) == 60
    assert len(o) == 1200

def test_schema():
    c = gen_candidates(5)[0]
    assert "raw_skills" in c and "resume_text" in c
    assert "city" in c and "years_exp" in c
    j = gen_jobs(5)[0]
    assert "required_skills" in j and "preferred_skills" in j
    assert "created_at" in j
    o = gen_outcomes(gen_candidates(10), gen_jobs(5), 20)[0]
    assert "candidate_id" in o and "job_id" in o
    assert "applied_at" in o and "shortlisted" in o

def test_files_exist():
    base = Path("data/synthetic")
    assert (base / "candidates.jsonl").exists()
    assert (base / "jobs.jsonl").exists()
    assert (base / "outcomes.jsonl").exists()
def test_deterministic_seed_42():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)
    assert run1 == run2
