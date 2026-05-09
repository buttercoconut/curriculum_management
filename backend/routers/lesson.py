"""Router for lesson related endpoints.

Lessons belong to a curriculum and are authored by a user.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import crud, schemas, models
from ..database import get_db

router = APIRouter()

FAKE_AUTHOR_ID = 1

@router.post("/", response_model=schemas.LessonRead, status_code=status.HTTP_201_CREATED)
async def create_lesson(lesson_in: schemas.LessonCreate, db: Session = Depends(get_db)):
    # Ensure curriculum exists
    curriculum = crud.get_curriculum(db, lesson_in.curriculum_id)
    if not curriculum:
        raise HTTPException(status_code=404, detail="Curriculum not found")
    return crud.create_lesson(db, lesson_in, FAKE_AUTHOR_ID)

@router.get("/", response_model=list[schemas.LessonRead])
async def read_lessons(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_lessons(db, skip=skip, limit=limit)

@router.get("/{lesson_id}", response_model=schemas.LessonRead)
async def read_lesson(lesson_id: int, db: Session = Depends(get_db)):
    db_lesson = crud.get_lesson(db, lesson_id)
    if not db_lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
    return db_lesson
