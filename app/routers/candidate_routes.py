from fastapi import APIRouter, UploadFile, File
import os
import re
from app.utils.file_parser import read_resume
from app.agents.resume_agent import ResumeAgent
from app.services.resume_service import ResumeService
from app.models.schedule_model import ScheduleRequest
from app.services.calendar_service import CalendarService
router = APIRouter()
JD_FOLDER = "job_description"

os.makedirs(
    JD_FOLDER,
    exist_ok=True
)

@router.post("/upload-jd")
async def upload_jd(
    file: UploadFile = File(...)
):

    file_path = os.path.join(
        JD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:

        buffer.write(
            await file.read()
        )

    return {
        "message":
        "JD uploaded successfully"
    }

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload-resumes")
async def upload_resumes(
    files: list[UploadFile] = File(...)
):

    uploaded_files = []

    for file in files:

        file_path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        with open(file_path, "wb") as buffer:

            buffer.write(
                await file.read()
            )

        uploaded_files.append(
            file.filename
        )

    return {
        "uploaded_files": uploaded_files
    }

@router.post("/analyze")
async def analyze():


    jd_files = os.listdir(
    JD_FOLDER
    )

    jd_path = os.path.join(
    JD_FOLDER,
    jd_files[0]
    )

    jd_text = read_resume(
    jd_path
    )

    agent = ResumeAgent()
    resume_service = ResumeService()

    results = []

    for file_name in os.listdir(
        UPLOAD_FOLDER
    ):

        file_path = os.path.join(
            UPLOAD_FOLDER,
            file_name
        )

        resume_text = read_resume(
            file_path
        )

        email = resume_service.extract_email(
        resume_text
        )

        analysis = agent.analyze_resume(
            resume_text,
            jd_text
        )

        score_match = re.search(
            r"Score\s*:?\s*(\d+)",
            analysis,
            re.IGNORECASE
        )

        score = (
            int(score_match.group(1))
            if score_match
            else 70
        )

        results.append({

    "name": file_name,

    "email": email,

    "score": score,

    "summary": analysis

    })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results

@router.post("/schedule")
async def schedule(
    request: ScheduleRequest
):

    calendar_service = CalendarService()

    for email in request.emails:

        calendar_service.create_event(
            email
        )

    return {

        "message":
        "Interview invitations sent successfully"

    }