from databases import Database
from app.core.config import settings

DATABASE_URL = settings.sqlalchemy_url

database = Database(DATABASE_URL)
