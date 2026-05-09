"""Pydantic schemas for request/response validation.

Each entity has a *Base* schema, a *Create* schema for POST requests, and a
*Read* schema for responses.  The schemas are intentionally simple – add
more fields as needed.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field

# ---------- User ----------
class UserBase(BaseModel):
    username: str = Field(..., max_length=50)
    email: EmailStr
    role: Optional[str] = "student"

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

class UserRead(UserBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

# ---------- Curriculum ----------
class CurriculumBase(BaseModel):
    title: str
    description: Optional[str] = None

class CurriculumCreate(CurriculumBase):
    pass

class CurriculumRead(CurriculumBase):
    id: int
    creator_id: int
    created_at: datetime

    class Config:
        orm_mode = True

# ---------- Lesson ----------
class LessonBase(BaseModel):
    title: str
    content: Optional[str] = None

class LessonCreate(LessonBase):
    curriculum_id: int

class LessonRead(LessonBase):
    id: int
    curriculum_id: int
    author_id: int
    created_at: datetime

    class Config:
        orm_mode = True

# ---------- Assignment ----------
class AssignmentBase(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None

class AssignmentCreate(AssignmentBase):
    lesson_id: int

class AssignmentRead(AssignmentBase):
    id: int
    lesson_id: int
    author_id: int
    created_at: datetime

    class Config:
        orm_mode = True
