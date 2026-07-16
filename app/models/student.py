# định nghĩa các bảng ánh xạ đến database
from app.models.base import Base
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, Enum as SQLEnum, ForeignKey
from enum import Enum


class StudentStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"


class Student(Base):

    __tablename__ = "students"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[StudentStatus] = mapped_column(
        SQLEnum(StudentStatus), default=StudentStatus.ACTIVE, nullable=False)

    # khóa ngoại
    department_id: Mapped[int] = mapped_column(
        ForeignKey("departments.id"), nullable=False)

    # thiết lập mqu 1 -n với department
    department: Mapped["Department"] = relationship(back_populates="students")
    enrollments: Mapped[list["Enrollment"]] = relationship(
    back_populates="student"
)


# =============================== BẢNG QUAN HỆ GIỮA COURSE VÀ STUDENT ===============================
