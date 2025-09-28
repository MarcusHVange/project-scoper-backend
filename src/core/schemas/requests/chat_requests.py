from datetime import datetime
from typing import List, Optional, Any, Dict
from pydantic import BaseModel

class ContentItem(BaseModel):
    type: str
    text: str

class Status(BaseModel):
    type: str
    reason: str

class Metadata(BaseModel):
    unstable_state: Optional[Any] = None
    unstable_annotations: List[Any] = []
    unstable_data: List[Any] = []
    custom: Dict[str, Any] = {}
    steps: List[Any] = []

class ChatMessage(BaseModel):
    id: str
    createdAt: datetime
    role: str
    content: List[ContentItem]
    status: Optional[Status] = None
    metadata: Metadata
    attachments: Optional[List[Any]] = None


class ChatRequest(BaseModel):
    messages: List[ChatMessage]
