from fastapi import FastAPI, HTTPException

from models import EmailRequest
from email_service import send_email

app = FastAPI(
    title="Life OS Email Service",
    description="Generic Email Service for Life OS",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "status": "running",
        "message": "Life OS Email Service"
    }


@app.post("/send-email")
def send(request: EmailRequest):

    success = send_email(
        request.email,
        request.subject,
        request.message
    )

    if success:
        return {
            "success": True,
            "message": "Email sent successfully"
        }

    raise HTTPException(
        status_code=500,
        detail="Failed to send email"
    )