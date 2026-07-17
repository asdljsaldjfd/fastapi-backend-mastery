from fastapi import FastAPI
import app.models
from app.database import engine, Base
from app import schemas


app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "API is running"}

@app.post("/employees/")
def create_employee(employee: schemas.EmployeeCreate):
    return employee

@app.get("/employees/")
def get_all_employees():
    pass

@app.get("/employees/{employee_id}")
def get_employee(employee_id:int):
    pass

@app.put("/emplyees/{employee_id}")
def update_employees(employee_id:int):
    pass

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):
    pass





if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000
    )