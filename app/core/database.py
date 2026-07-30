from databases import Database
from app.core.config import settings

DATABASE_URL = (
    f"postgresql://{settings.database_user}:{settings.database_password}@{settings.database_host}:{settings.database_port}/{settings.database_name}"
)

database = Database(DATABASE_URL)
