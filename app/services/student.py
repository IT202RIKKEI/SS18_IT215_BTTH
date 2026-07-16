# hàm service sử lí logic
from sqlalchemy.orm import Session
from app.models.department import Department
from app.models.student import Student
from app.models.enrollment import Enrollment


# =============================== THÊM MỚI KHOA ===============================
def new_department_service(db: Session, department_data):

    # check trùng trước
    is_duplicated = db.query(Department).filter(
        Department.name == department_data.get("name", None).lower()).first()

    if is_duplicated:
        return "DUPLICATED_CODE"

    try:
        new_department = Department(**department_data)
        db.add(new_department)
        db.commit()
        db.refresh(new_department)

        return new_department
    except Exception as e:
        db.rollback()
        raise e


# =============================== REGION ===============================
def new_student_service(db: Session, new_student_data):

    # kiểm tra khoa có tồn tại hay không
    is_exists_dp = db.query(Department).filter(
        Department.id == new_student_data.get("department_id", "CON CAC")).first()

    if not is_exists_dp:
        return "NOT_DEPARTMENT_CODE"

    try:
        new_student_orm = Student(**new_student_data)

        db.add(new_student_orm)
        db.commit()
        db.refresh(new_student_orm)

        return new_student_orm

    except Exception as e:
        db.rollback()
        raise e
    

# =============================== END REGION ===============================
def get_student_detail_service(db, student_id):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        return None

    return student