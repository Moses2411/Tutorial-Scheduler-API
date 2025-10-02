from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from auth.oauth2 import get_current_user
from db.database import get_db
from db.models import User, Course, Schedule
from db.schemas import ScheduleCreate, ScheduleResponse
from sqlalchemy import func

router = APIRouter(
    prefix="/schedule",
    tags=["Schedule"]
)


@router.post("/vote")
def vote_schedule(request: ScheduleCreate, loggedIn = Depends(get_current_user), db: Session = Depends(get_db)):

    Limit = 10

    student = db.query(User).filter(User.id == request.student_id).first()
    if student != loggedIn:
        raise HTTPException(status_code=403, detail="Invalid ID, please use your own ID")
    
    course = db.query(Course).filter(Course.id == request.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found") 
    
    count = db.query(Schedule).filter(Schedule.course_id == request.course_id).count()
    if count > Limit:
        raise HTTPException(status_code=400, detail="Schedule has already been decided for this course. Kindly check the decided schedule for this course's tutorial")
    
    already_vote = db.query(Schedule).filter(Schedule.student_id == student.id, Schedule.course_id == course.id).first()
    if already_vote:
        already_vote.time = request.time
        already_vote.day = request.day
    else:
        new_vote = Schedule(
            student_id=student.id,
            course_id=course.id,
            time=request.time,
            day=request.day
        )
        db.add(new_vote)
    db.commit()
    time_12hr = request.time.strftime("%I:%M %p")
    regNo=student.regNo
    course_code = course.course_code
    time = time_12hr
    day = request.day

    return {"Hello " f'{regNo}! you successfully voted for {course_code} tutorials to take place on {day} at {time}'}

@router.get('/', response_model=list[ScheduleResponse])
def view_all_schedules(db: Session = Depends(get_db)):
    return db.query(Schedule).all()



@router.get("/{course_code}")
def get_schedule_result(course_code: str, db: Session = Depends(get_db)):
    course_code = course_code.upper()
    course = db.query(Course).filter(Course.course_code == course_code).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    max = 10
    schedule = db.query(Schedule).filter(Schedule.course_id == course.id).count()
    if schedule < max:
        raise HTTPException(status_code=403, detail=f"Minimum number of schedules for decision making is 10, only {schedule} has been made so far: Invite more friends to create a schedule for this course")

    time_results = (
        db.query(Schedule.time, func.count(Schedule.time)).filter(Schedule.course_id == course.id)
        .group_by(Schedule.time)
        .order_by(func.count(Schedule.time).desc())
        .all()
    )

    if not time_results:
        raise HTTPException(status_code=404, detail="Undecided")

    day_results = (
        db.query(Schedule.day, func.count(Schedule.day)).filter(Schedule.course_id == course.id)
        .group_by(Schedule.day)
        .order_by(func.count(Schedule.day).desc())
        .all()
    )

    if not day_results:
        raise HTTPException(status_code=403, detail="undecided")

    
    best_time, votes = time_results[0]
    best_day, votes = day_results[0]
    return {
        "course_code": course_code,
        "chosen_time": best_time,
        "chosen_day": best_day,     
    }

@router.delete("/{course_id}")
def delete_schedule_by_course(course_id: int, db: Session = Depends(get_db), loggedin=Depends(get_current_user)):

    schedule = db.query(Schedule).filter(Schedule.course_id == course_id, Schedule.student_id == loggedin.id).first()
    if not schedule:
        raise HTTPException(status_code=404, detail="No schedule found for this course by the current user")

    db.delete(schedule)
    db.commit()
    return {"message": f"Your schedule for course {course_id} was deleted successfully"}


