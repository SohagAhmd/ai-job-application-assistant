from src.services.resume_service import analyze_resume

resume = """
John Smith
Email: john@example.com

Python Backend Developer with 2 years of experience.

Skills:
Python, FastAPI, PostgreSQL, SQLAlchemy, Redis.

Work Experience:
Worked as a Python Developer at ABC Technologies for 2 years.

Education:
BSc in Computer Science.
"""

result = analyze_resume(resume)

print(type(result))
print(result)