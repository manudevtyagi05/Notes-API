from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Annotated
from datetime import datetime


class NoteCreate(BaseModel):
    title: Annotated[str, Field(..., min_length=1, max_length=200)]
    content: Annotated[str, Field(..., min_length=1)]


class NoteUpdate(BaseModel):
    title: Annotated[Optional[str], Field(default=None, min_length=1, max_length=200)]
    content: Annotated[Optional[str], Field(default=None, min_length=1)]


class NoteResponse(BaseModel):
    id: int
    title: str
    content: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
