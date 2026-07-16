from pydantic import Field, BaseModel


class DepartmentCreate(BaseModel):

    id: int = Field(description="Nhập id hợp lệ")
    name: str = Field(min_length=1, description="Nhập tên khoa hợp lệ")
