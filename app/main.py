from fastapi import FastAPI

from app.api.v1.students import router as students_router
from app.core.database import database

app = FastAPI(title="FastPro Student API")
app.include_router(students_router)


@app.on_event("startup")
async def startup() -> None:
    await database.connect()


@app.on_event("shutdown")
async def shutdown() -> None:
    await database.disconnect()
