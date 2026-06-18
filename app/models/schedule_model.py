from pydantic import BaseModel

class ScheduleRequest(
    BaseModel
):

    emails: list[str]