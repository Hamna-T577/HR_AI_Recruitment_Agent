from app.services.resume_service import ResumeService

service = ResumeService()

text = """
John Doe
john@gmail.com
"""

print(
    service.extract_email(text)
)