from app.models.student import Student
from app.models.course import Course, CourseStatus
from app.models.enrollment import Enrollment
from app.models.student import StudentStatus


def create_enrollment_service(db, data):

    student = db.query(Student).filter(
        Student.id == data.student_id
    ).first()

    if not student:
        return "NOT_STUDENT"

    if student.status != StudentStatus.ACTIVE:
        return "STUDENT_INACTIVE"

    course = db.query(Course).filter(
        Course.id == data.course_id
    ).first()

    if not course:
        return "NOT_COURSE"

    if course.status != CourseStatus.OPEN:
        return "COURSE_CLOSED"

    duplicated = db.query(Enrollment).filter(
        Enrollment.student_id == data.student_id,
        Enrollment.course_id == data.course_id
    ).first()

    if duplicated:
        return "DUPLICATED"

    new_enrollment = Enrollment(
        student_id=data.student_id,
        course_id=data.course_id
    )

    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment