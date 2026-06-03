from fastapi import APIRouter
from model import Course
import json

course_router = APIRouter()


@course_router.post("/course")
async def add_course(course: Course) -> dict:

    with open("courses.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    data.append(course.model_dump())

    with open("courses.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    return {
        "msg": "course added successfully"
    }



@course_router.get("/course")
async def retrieve_courses() -> dict:

    with open("courses.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    return {
        "courses": data
    }
