import json, random
from pathlib import Path

random.seed(42)

FIRST = ["Ayesha","Fatima","Ali","Ahmed","Sara","Hassan","Maryam","Bilal","Zara","Usman","Hira","Hamza","Amna","Danish","Noor","Umar"]
LAST = ["Khan","Ahmed","Ali","Hussain","Malik","Shah","Raza","Javed","Akhtar","Qureshi"]
TITLES = ["Software Engineer","Data Analyst","Frontend Developer","Backend Developer","ML Engineer","QA Engineer","Product Manager","UI Designer"]
SKILLS_POOL = ["Python","SQL","Machine Learning","JavaScript","React","Node.js","Pandas","Numpy","TensorFlow","AWS","Docker","Git","Excel","Power BI","Java","HTML","CSS","Django","Flask"]
CITIES = ["Karachi","Lahore","Islamabad","Rawalpindi","Hyderabad","Faisalabad","Multan","Peshawar"]
EDU = ["BS Computer Science","BS Software Engineering","BS Data Science","BBA","MS Computer Science"]
COMPANIES = ["TechSolutions","DataWiz","CloudNine","SoftServe","InnovateX","NextGen Labs","BrightTech","CodeCraft"]

OUT = Path("data")
OUT.mkdir(exist_ok=True)

candidates = []
for i in range(1, 301):
    skills = random.sample(SKILLS_POOL, random.randint(3, 8))
    years = random.randint(0, 10)
    title = random.choice(TITLES)
    name = f"{random.choice(FIRST)} {random.choice(LAST)}"
    city = random.choice(CITIES)
    profile = f"{name} is a {title} with {years} years of experience based in {city}. " + " ".join([f"Skilled in {s}." for s in skills]) + " Passionate about building real world products, learning new technologies, collaborating with teams, solving problems and delivering high quality work on time with strong communication and dedication to continuous growth and excellence in every project."
    candidates.append({"id": f"C{i:03d}","name": name,"title": title,"years_experience": years,"skills": skills,"location": city,"education": random.choice(EDU),"profile_text": profile})

jobs = []
for j in range(1, 61):
    req = random.sample(SKILLS_POOL, random.randint(4, 7))
    title = random.choice(TITLES)
    jobs.append({"id": f"J{j:03d}","title": title,"company": random.choice(COMPANIES),"required_skills": req,"min_experience": random.randint(0, 5),"location": random.choice(CITIES),"salary_range": f"{random.randint(50,150)}k - {random.randint(160,300)}k PKR","description": f"We are hiring a {title} to join our team. Required skills include {', '.join(req)}. You will work on exciting projects, collaborate with talented engineers, build scalable systems, write clean code, participate in reviews, and grow your career with learning opportunities and supportive culture in a fast growing company."})

outcomes = []
for k in range(1200):
    cand = random.choice(candidates)
    job = random.choice(jobs)
    overlap = len(set(cand["skills"]) & set(job["required_skills"]))
    matched = overlap >= 2
    hired = matched and random.random() > 0.6
    outcomes.append({"candidate_id": cand["id"],"job_id": job["id"],"applied": True,"matched": matched,"hired": hired,"interview_score": round(random.uniform(40, 98), 1) if matched else round(random.uniform(20, 70), 1),"notes": "Good skill overlap" if matched else "Low skill match"})

def save(name, rows):
    with open(OUT / name, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")

save("candidates.jsonl", candidates)
save("jobs.jsonl", jobs)
save("outcomes.jsonl", outcomes)
print(f"Done! {len(candidates)} candidates, {len(jobs)} jobs, {len(outcomes)} outcomes")
