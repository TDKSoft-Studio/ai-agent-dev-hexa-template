# src/domain/validators.py
from pydantic import BaseModel, Field, validator
from typing import Optional

class MessageValidator(BaseModel):
    role: str = Field(..., pattern="^(system|user|assistant)$")
    content: str = Field(..., min_length=1, max_length=32000)
    
    @validator('content')
    def sanitize_content(cls, v):
        # Éviter injection
        import html
        return html.escape(v)[:32000]

class AgentRequest(BaseModel):
    message: MessageValidator
    temperature: Optional[float] = Field(0.7, ge=0.0, le=1.0)
    max_tokens: Optional[int] = Field(1024, ge=1, le=8192)
