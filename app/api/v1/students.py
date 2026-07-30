from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select, update, delete

from app.schemas.student import StudentCreate, StudentUpdate, StudentInDB
from app.models.student import students
from app.core.database import database

router = APIRouter(prefix="/students", tags=["students"])


@router.post("/", response_model=StudentInDB, status_code=status.HTTP_201_CREATED)
async def create_student(student: StudentCreate):
    query = students.insert().values(
        first_name=student.first_name,
        last_name=student.last_name,
        email=student.email,
        age=student.age,
    )
    student_id = await database.execute(query)
    return {**student.dict(), "id": student_id}


@router.get("/", response_model=list[StudentInDB])
async def list_students():
    query = select(students)
    rows = await database.fetch_all(query)
    return [StudentInDB(**row) for row in rows]


@router.get("/{student_id}", response_model=StudentInDB)
async def get_student(student_id: int):
    query = select(students).where(students.c.id == student_id)
    row = await database.fetch_one(query)
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return StudentInDB(**row)


@router.put("/{student_id}", response_model=StudentInDB)
async def update_student(student_id: int, student: StudentUpdate):
    query = select(students).where(students.c.id == student_id)
    existing = await database.fetch_one(query)
    if existing is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")

    update_data = student.dict(exclude_unset=True)
    if not update_data:
        return StudentInDB(**existing)

    query = (
        update(students)
        .where(students.c.id == student_id)
        .values(**update_data)
        .returning(*students.c)
    )
    row = await database.fetch_one(query)
    return StudentInDB(**row)


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_student(student_id: int):
    query = delete(students).where(students.c.id == student_id)
    result = await database.execute(query)
    if result == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return None
