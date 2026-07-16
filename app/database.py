# thiết lập kết nối đến database

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.orm import DeclarativeBase


DATABASE_URL = "mysql+pymysql://root:01884814110Loc*@localhost:3306/school_db"

Engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(
    bind=Engine,
    autoflush=False,
    autocommit=False
)


class Base(DeclarativeBase):
    pass

# thiết lập vòng đời cho request


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
