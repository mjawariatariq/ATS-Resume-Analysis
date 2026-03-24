# Manages interview scheduling:

# Time slots, conflict checks

# Could use Google Calendar APIs.


# backend/routes/scheduling.py

from fastapi import APIRouter
from backend.schemas import InterviewRequest, InterviewResponse
from backend.utils.google_calendar import schedule_interview
from backend.utils.notifications import send_email

router = APIRouter()

@router.post("/schedule-interview", response_model=InterviewResponse)
def schedule_interview_api(data: InterviewRequest):
    event_link = schedule_interview(
        candidate_email=data.candidate_email,
        interviewer_email=data.interviewer_email,
        date_time=data.date_time
    )

    # Send email
    subject = "Interview Scheduled"
    body = f"Your interview is scheduled. Join here: {event_link}"
    send_email(data.candidate_email, subject, body)

    return {"event_link": event_link}


@router.post("/schedule-interview", response_model=InterviewResponse)
def schedule_interview_api(data: InterviewRequest):
    event_link = schedule_interview(
        candidate_email=data.candidate_email,
        interviewer_email=data.interviewer_email,
        date_time=data.date_time
    )

    subject = "Interview Scheduled"
    body = f"Your interview is scheduled. Join here: {event_link}"
    send_email(data.candidate_email, subject, body)

    return {"event_link": event_link}
