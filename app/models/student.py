from sqlalchemy import Table, Column, Integer, String, MetaData

metadata = MetaData()

students = Table(
    "students",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("first_name", String(length=100), nullable=False),
    Column("last_name", String(length=100), nullable=False),
    Column("email", String(length=255), nullable=False, unique=True),
    Column("age", Integer, nullable=True),
)
