from fastapi import FastAPI
from pydantic import BaseModel
import asyncio
app=FastAPI()
class Student(BaseModel):
    id:str 
    name:str
    age:int
    password:str
students_db: list[Student] = []
@app.get("/")
def root():
    return {"msg":"this is employee data "}
@app.post("/stud", response_model=Student, status_code=201)
async def asycreate_student(student: Student):
    await asyncio.sleep(5)# ye process ko 5 second ke liye delay kar dega
    students_db.append(student)
    return student
#asycs and await ka use is liye kiya hai taki agar humne future me koi aisa process add kiya jo time consuming ho to usko handle kar sake.
#async function ke andar hum await ka use karte hai taki hum kisi bhi time consuming process ko wait kar sake aur uske baad hi next line execute ho.