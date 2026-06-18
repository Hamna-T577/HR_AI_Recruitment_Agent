from app.services.llm_service import LLMService

llm = LLMService()

response = llm.generate(
    "Tell me about Python"
)

print(response)