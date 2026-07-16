# from pydantic import BaseModel
from enum import Enum
from pydantic import Field, BaseModel
from app.schemas.department import DepartmentCreate as DepartmentShow
# 1. Định nghĩa Enum cho Trạng thái


class StudentStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

# 2. Schema hiển thị thông tin sinh viên


class StudentShow(BaseModel):
    id: int
    full_name: str
    status: StudentStatus
    department_id: int
    department_data: DepartmentShow
    # Cấu hình để Pydantic tự động map dữ liệu từ Object SQLAlchemy sang
    model_config = {
        "from_attributes": True
    }


class StudentCreate(BaseModel):
    id: int
    full_name: str
    status: StudentStatus
    department_id: int

    # Cấu hình để Pydantic tự động map dữ liệu từ Object SQLAlchemy sang
    model_config = {
        "from_attributes": True
    }


