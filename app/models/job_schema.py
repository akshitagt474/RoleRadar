from pydantic import BaseModel
from typing import Optional

class JobAIResponse(BaseModel):
    title: str
    company: str
    location: Optional[str]
    summary: str