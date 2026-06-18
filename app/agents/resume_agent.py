from app.services.llm_service import LLMService


class ResumeAgent:

    def analyze_resume(
        self,
        resume_text,
        jd_text

    ):

        
        prompt = f"""
You are a senior HR Recruiter.

Compare the candidate resume with the uploaded job description.
Return ONLY:

Candidate Name:
Skills:
Experience:
Education:
Score:
Recommendation:
Summary:

Summary should be maximum one sentence.

Recommendation must be one of:
Selected
Consider
Rejected

Uploaded Job Description:
{jd_text}

Candidate Resume:
{resume_text}
"""




        llm = LLMService()

        return llm.generate(
            prompt
        )