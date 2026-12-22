import json, random
from pathlib import Path
from datetime import datetime, timedelta

SEED = 42
random.seed(SEED)

FIRST = ["Danish","Ayesha","Ali","Fatima","Hassan","Sana","Usman","Mahnoor","Bilal","Zara"]
LAST = ["Khan","Ahmed","Ali","Shah","Malik","Raza","Hussain","Fatima","Iqbal","Sheikh"]
TITLES = ["Data Analyst","Software Engineer","ML Engineer","Web Developer","Data Scientist"]
SKILLS = ["Python","python ","PYTHON","Node.js","NodeJS","SQL","JavaScript","Machine Learning","TensorFlow","Git"]
CITIES = ["Karachi","Lahore","Islamabad","Rawalpindi","Hyderabad"]
BASE = datetime(2025, 6, 1)

def gen_candidates(n=300):
    out=[]
    for i in range(n):
        exp = 0 if i % 10 == 0 else random.randint(1,12)
        raw = random.sample(SKILLS, random.randint(2,6)) if exp>0 else random.sample(SKILLS, 2)
        name = f"{random.choice(FIRST)} {random.choice(LAST)}"
        city = random.choice(CITIES)
        out.append({"candidate_id":f"C{i+1:03d}","name":name,"title":random.choice(TITLES),"city":city,"years_exp":exp,"raw_skills":raw,"resume_text":f"{name} is a {random.choice(TITLES)} with {exp} years experience in {city}. Skills: {', '.join(raw)}."})
    return out

def gen_jobs(n=60):
    out=[]
    for i in range(n):
        out.append({"job_id":f"J{i+1:03d}","title":random.choice(TITLES),"company":f"Company {i+1}","required_skills":random.sample(SKILLS,3),"preferred_skills":random.sample(SKILLS,2),"created_at":(BASE+timedelta(days=random.randint(0,180))).isoformat()})
    return out

def gen_outcomes(cands, jobs, n=1200):
    out=[]
    for _ in range(n):
        c=random.choice(cands); j=random.choice(jobs)
        out.append({"candidate_id":c["candidate_id"],"job_id":j["job_id"],"applied_at":(BASE+timedelta(days=random.randint(0,180))).isoformat(),"shortlisted":random.randint(0,1),"applied":1,"matched":random.randint(0,1),"hired":random.randint(0,1)})
    return out
      def generate_dataset(seed=42):
    random.seed(seed)
    cands = gen_candidates(300)
    jobs = gen_jobs(60)
    outs = gen_outcomes(cands, jobs, 1200)
    return {"candidates": cands, "jobs": jobs, "outcomes": outs}

if __name__=="__main__":
    base=Path("data/synthetic"); base.mkdir(parents=True,exist_ok=True)
    c=gen_candidates(); j=gen_jobs(); o=gen_outcomes(c,j)
    for name,data in [("candidates.jsonl",c),("jobs.jsonl",j),("outcomes.jsonl",o)]:
        with open(base/name,"w") as f:
            for r in data: f.write(json.dumps(r,sort_keys=True)+"\n")
    print("Done! 300, 60, 1200 seed=42")
 
