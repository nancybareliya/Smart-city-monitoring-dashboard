from fastapi    import FastAPI, Depends
from pydantic import BaseModel
app = FastAPI()
class Student(BaseModel):
    id:str 
    name:str

@app.get("/get/{id}")
def get_student(id:str, password:str, student: Student=Depends()):
    return {"id":student.id,
            "name":student.name,
            "password":password
            }    
@app.get("/get/{id}")
def get_student(id:str, password:str, student: Student=Depends()):
    return {"id":student.id,
            "name":student.name,
            "password":password
            }
#dependency injection ka use humne isliye kiya hai taki agar humne future me Student
#  model me koi naya field add kiya to hume har route me usko manually add na karna pade.