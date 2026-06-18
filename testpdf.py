from app.utils.file_parser import read_pdf
from app.utils.file_parser import read_resume


# text = read_pdf(
#     "uploads/TASK_01_HR_AI_Recruitment_Agent (1).docx"
# )
text = read_resume(
    "uploads/TASK_01_HR_AI_Recruitment_Agent (1).docx"
)
print(text)