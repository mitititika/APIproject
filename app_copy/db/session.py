from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from app_copy.core.config import get_settings

settings = get_settings()

engine = create_engine(settings.database_url)
Sessionlocal = sessionmaker(bind=engine)


def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()    





