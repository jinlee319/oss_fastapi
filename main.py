import json
import os
from fastapi import FastAPI, HTTPException
from model import Course

app = FastAPI()
DATA_FILE = "courses.json"


def load_courses():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=2)
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_courses(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


@app.get("/courses")
async def get_courses():
    return load_courses()


@app.post("/courses")
async def add_course(course: Course):
    try:
        data = load_courses()
        data.append(course.model_dump())
        save_courses(data)
        return {"msg": "course added successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))