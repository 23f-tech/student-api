from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import csv

app = FastAPI()

# Enable CORS for GET requests from any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

students = []

# Read CSV file when the server starts
with open("q-fastapi.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        students.append({
            "studentId": int(row["studentId"]),
            "class": row["class"]
        })


@app.get("/api")
async def get_students(class_: Optional[List[str]] = Query(default=None, alias="class")):
    if class_:
        filtered_students = [
            student for student in students
            if student["class"] in class_
        ]
        return {"students": filtered_students}

    return {"students": students}


@app.get("/")
async def root():
    return {"message": "Student API is running"}