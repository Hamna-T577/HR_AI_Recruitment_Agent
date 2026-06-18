import re

class ResumeService:

    def extract_email(
        self,
        text
    ):

        emails = re.findall(
            r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
            text
        )

        return emails[0] if emails else None