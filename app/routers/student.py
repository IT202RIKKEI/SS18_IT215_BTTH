# định nghĩa router

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.student import Student
from app.schemas.student import StudentCreate
import app.services.student as sv


student_router = APIRouter(
    prefix="/students",
    tags=["QUẢN LÍ SINH VIÊN"]
)

# =============================== REGION ===============================


@student_router.post("/")
def new_student_route(new_student_data: StudentCreate, db: Session = Depends(get_db)):
    try:
        result = sv.new_student_service(
            db=db, new_student_data=new_student_data.model_dump())

        if result == "NOT_DEPARTMENT_CODE":
            raise HTTPException(status_code=404, detail="Không tìm thấy khoa")

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Thất bại: {e}"
        )

# =============================== END REGION ===============================
@student_router.get("/{student_id}")
def get_student(student_id: int,
                db: Session = Depends(get_db)):

    student = sv.get_student_detail_service(db, student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sinh viên"
        )

    return {
        "student": student.full_name,
        "department": student.department.name,
        "courses": [
            {
                "id": e.course.id,
                "name": e.course.name
            }
            for e in student.enrollments
        ]
    }
    


from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.enrollment import EnrollmentCreate
import app.services.enrollment as sv

router = APIRouter(
    prefix="/enrollments",
    tags=["ENROLLMENTS"]
)


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED
)
def create_enrollment(
    data: EnrollmentCreate,
    db: Session = Depends(get_db)
):

    result = sv.create_enrollment_service(db, data)

    if result == "NOT_STUDENT":
        raise HTTPException(404, "Không tìm thấy sinh viên")

    if result == "STUDENT_INACTIVE":
        raise HTTPException(400, "Sinh viên không hoạt động")

    if result == "NOT_COURSE":
        raise HTTPException(404, "Không tìm thấy khóa học")

    if result == "COURSE_CLOSED":
        raise HTTPException(400, "Khóa học đã đóng")

    if result == "DUPLICATED":
        raise HTTPException(409, "Sinh viên đã đăng ký")

    return {
        "message": "Đăng ký thành công",
        "data": result
    }