"""CRUD helper functions.

These functions encapsulate database operations so that routers stay thin.
They use the `Session` dependency from `database.get_db`.
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from . import models, schemas

# ---------- User ----------

def get_user(db: Session, user_id: int) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_user_by_username(db: Session, username: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.username == username).first()


def create_user(db: Session, user_in: schemas.UserCreate) -> models.User:
    fake_hashed = user_in.password + "notreallyhashed"
    db_user = models.User(
        username=user_in.username,
        email=user_in.email,
        hashed_password=fake_hashed,
        role=user_in.role,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# ---------- Curriculum ----------

def get_curriculum(db: Session, curriculum_id: int) -> Optional[models.Curriculum]:
    return db.query(models.Curriculum).filter(models.Curriculum.id == curriculum_id).first()


def get_curriculums(db: Session, skip: int = 0, limit: int = 10) -> List[models.Curriculum]:
    return db.query(models.Curriculum).offset(skip).limit(limit).all()


def create_curriculum(db: Session, curriculum_in: schemas.CurriculumCreate, creator_id: int) -> models.Curriculum:
    db_curriculum = models.Curriculum(**curriculum_in.dict(), creator_id=creator_id)
    db.add(db_curriculum)
    db.commit()
    db.refresh(db_curriculum)
    return db_curriculum

# ---------- Lesson ----------

def get_lesson(db: Session, lesson_id: int) -> Optional[models.Lesson]:
    return db.query(models.Lesson).filter(models.Lesson.id == lesson_id).first()


def get_lessons(db: Session, skip: int = 0, limit: int = 10) -> List[models.Lesson]:
    return db.query(models.Lesson).offset(skip).limit(limit).all()


def create_lesson(db: Session, lesson_in: schemas.LessonCreate, author_id: int) -> models.Lesson:
    db_lesson = models.Lesson(**lesson_in.dict(), author_id=author_id)
    db.add(db_lesson)
    db.commit()
    db.refresh(db_lesson)
    return db_lesson

# ---------- Assignment ----------

def get_assignment(db: Session, assignment_id: int) -> Optional[models.Assignment]:
    return db.query(models.Assignment).filter(models.Assignment.id == assignment_id).first()


def get_assignments(db: Session, skip: int = 0, limit: int = 10) -> List[models.Assignment]:
    return db.query(models.Assignment).offset(skip).limit(limit).all()


def create_assignment(db: Session, assignment_in: schemas.AssignmentCreate, author_id: int) -> models.Assignment:
    db_assignment = models.Assignment(**assignment_in.dict(), author_id=author_id)
    db.add(db_assignment)
    db.commit()
    db.refresh(db_assignment)
    return db_assignment
