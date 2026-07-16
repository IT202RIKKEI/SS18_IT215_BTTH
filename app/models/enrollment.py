# BẢNG TRUNG GIAN
from app.models.base import Base
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, Enum as SQLEnum, ForeignKey
from enum import Enum


class Enrollment(Base):

    __tablename__ = "enrollments"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    student_id: Mapped[int] = mapped_column(
        ForeignKey("students.id"), nullable=False)
    course_id: Mapped[int] = mapped_column(
        ForeignKey("courses.id"), nullable=False)

    # thiết kế mối quan hệ 1-N đến 2 bảng đích, vì đây là bảng trung gian
    student: Mapped["Student"] = relationship(
        back_populates="enrollments"
    )
    course: Mapped["Course"] = relationship(
        back_populates="enrollments"
    )
