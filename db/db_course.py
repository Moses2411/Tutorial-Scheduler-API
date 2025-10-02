from sqlalchemy.orm import Session
from db.models import Course

def seed_courses(db: Session):
    courses = [
        {"course_code": "COSC401"},
        {"course_code": "COSC403"},
        {"course_code": "COSC407"},
        {"course_code": "COSC411"},
        {"course_code": "COSC301"},
        {"course_code": "COSC303"},
        {"course_code": "COSC305"},
        {"course_code": "COSC309"},
        {"course_code": "COSC203"},
        {"course_code": "COSC205"},
        {"course_code": "COSC208"},
        {"course_code": "COSC211"},
        {"course_code": "COSC212"},
    ]

    for c in courses:
        exists = db.query(Course).filter(Course.course_code == c["course_code"]).first()
        if not exists:  # prevent duplicates
            new_course = Course(course_code=c["course_code"])
            db.add(new_course)
    db.commit()
