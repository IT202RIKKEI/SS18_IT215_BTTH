# định nghĩa router
from fastapi import HTTPException
from fastapi import APIRouter, status
from app.schemas.department import DepartmentCreate
import app.services.student as sv
from sqlalchemy.orm import Session
from fastapi import Depends
from app.database import get_db

department_router = APIRouter(
    prefix="/departments",
    tags=["QUẢN LÍ KHOA"]
)


@department_router.post("/", status_code=status.HTTP_200_OK)
def new_department_route(department_data: DepartmentCreate, db: Session = Depends(get_db)):
    try:
        result = sv.new_department_service(
            db=db, department_data=department_data.model_dump())

        if result == "DUPLICATED_CODE":
            raise HTTPException(
                status_code=409,
                detail="tên khoa đã tồn tại"
            )

        return {
            "status_code": "400",
            "message": "Thành công",
            "data": result
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=422, detail=f"Lỗi sự cố: {e}")
