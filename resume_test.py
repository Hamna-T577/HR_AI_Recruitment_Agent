from app.utils.file_parser import read_pdf
from app.agents.resume_agent import ResumeAgent

resume_text = read_pdf(
    "uploads/shadiya-shirin-v-1page (1).pdf"
)

job_description = """
Python FastAPI Developer
"""

agent = ResumeAgent()

result = agent.analyze_resume(
    resume_text,
    job_description
)

print(result)