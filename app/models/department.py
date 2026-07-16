# bảng khoa
from app.models.base import Base
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String


class Department(Base):

    __tablename__ = "departments"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    # thiết lập mối quan hệ 1 nhiều với students
    students: Mapped[list["Student"]] = relationship(
        back_populates="department")
    enrollments: Mapped[list["Enrollment"]] = relationship(
    back_populates="course"
)