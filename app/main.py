from fastapi import FastAPI, status
from .database import Engine
from app.models.student import Student
from app.models.base import Base
from app.routers.department import department_router
from app.routers.student import student_router


app = FastAPI()

Base.metadata.create_all(bind=Engine)


# =============================== CHECK HEALTH ===============================
@app.get("/health", status_code=status.HTTP_200_OK)
def check_health():

    return "Tôi ổn"
# =============================== END REGION ===============================


app.include_router(department_router)
app.include_router(student_router)
