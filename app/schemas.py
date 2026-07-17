from pydantic import BaseModel


class EmployeeCreate(BaseModel):
    name: str
    email: str
    salary: int