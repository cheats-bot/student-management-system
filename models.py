from pydantic import BaseModel, ConfigDict, Field


class StudentCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1, max_length=100)
    marks: float = Field(ge=0, le=100, description="Marks from 0 to 100")


class Student(StudentCreate):
    id: int
