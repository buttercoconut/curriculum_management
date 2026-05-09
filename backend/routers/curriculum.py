"""Router for curriculum related endpoints.

Provides CRUD operations for curriculums.  The creator is inferred from a
hard‑coded user id for demonstration purposes – replace with real auth.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import crud, schemas, models
from ..database import get_db

router = APIRouter()

# In a real app this would come from the authenticated user
FAKE_CREATOR_ID = 1

@router.post("/", response_model=schemas.CurriculumRead, status_code=status.HTTP_201_CREATED)
async def create_curriculum(curriculum_in: schemas.CurriculumCreate, db: Session = Depends(get_db)):
    return crud.create_curriculum(db, curriculum_in, FAKE_CREATOR_ID)

@router.get("/", response_model=list[schemas.CurriculumRead])
async def read_curriculums(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_curriculums(db, skip=skip, limit=limit)

@router.get("/{curriculum_id}", response_model=schemas.CurriculumRead)
async def read_curriculum(curriculum_id: int, db: Session = Depends(get_db)):
    db_curriculum = crud.get_curriculum(db, curriculum_id)
    if not db_curriculum:
        raise HTTPException(status_code=404, detail="Curriculum not found")
    return db_curriculum
