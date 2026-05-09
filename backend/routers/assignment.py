"""Router for assignment related endpoints.

Assignments belong to a lesson and are created by a user.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import crud, schemas, models
from ..database import get_db

router = APIRouter()

FAKE_AUTHOR_ID = 1

@router.post("/", response_model=schemas.AssignmentRead, status_code=status.HTTP_201_CREATED)
async def create_assignment(assignment_in: schemas.AssignmentCreate, db: Session = Depends(get_db)):
    lesson = crud.get_lesson(db, assignment_in.lesson_id)
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
    return crud.create_assignment(db, assignment_in, FAKE_AUTHOR_ID)

@router.get("/", response_model=list[schemas.AssignmentRead])
async def read_assignments(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_assignments(db, skip=skip, limit=limit)

@router.get("/{assignment_id}", response_model=schemas.AssignmentRead)
async def read_assignment(assignment_id: int, db: Session = Depends(get_db)):
    db_assignment = crud.get_assignment(db, assignment_id)
    if not db_assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    return db_assignment
