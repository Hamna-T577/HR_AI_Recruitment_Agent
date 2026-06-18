from groq import Groq

from app.config.settings import (
    GROQ_API_KEY
)

class LLMService:

    def __init__(self):

        self.client = Groq(
            api_key=GROQ_API_KEY
        )

    def generate(
        self,
        prompt
    ):

        response = self.client.chat.completions.create(

            model="llama-3.1-8b-instant",

            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ]

        )

        return response.choices[0].message.content