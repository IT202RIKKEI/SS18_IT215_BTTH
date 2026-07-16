from app.models.base import Base
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, Enum as SQLEnum, ForeignKey
from enum import Enum


class CourseStatus(str, Enum):
    OPEN = "OPEN"
    CLOSED = "CLOSED"


class Course(Base):

    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[CourseStatus] = mapped_column(
        SQLEnum(CourseStatus), default=CourseStatus.OPEN, nullable=False)
    