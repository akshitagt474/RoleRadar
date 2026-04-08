import os
import json
from groq import AsyncGroq
from ..models.job_schema import JobAIResponse

client = AsyncGroq(api_key=os.getenv("GROQ_API_KEY"))

async def analyze_job_content(markdown: str) -> JobAIResponse:
    completion = await client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # Free, fast, and very capable
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a professional job market analyst. "
                    "Extract job details and return ONLY a valid JSON object "
                    "with exactly these keys: title, company, location, summary. "
                    "No explanation, no markdown, just raw JSON."
                )
            },
            {
                "role": "user",
                "content": markdown
            }
        ],
        temperature=0,
        response_format={"type": "json_object"},  # Forces clean JSON output
    )
    data = json.loads(completion.choices[0].message.content)
    return JobAIResponse(**data)