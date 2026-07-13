from pydantic import BaseModel
from typing import Optional, Any
from fastapi import Request
from datetime import datetime

class BaseResponse(BaseModel):
    status_code: int
    message: str
    data: Optional[Any] = None
    error: Optional[Any] = None
    timestamp: str
    path: str

def create_response(
        req: Request,
        status_code: str,
        message: str,
        data: Any = None,
        error: Any = None
):
    return BaseResponse (
        status_code=status_code,
        message=message,
        data=data,
        error=error,
        timestamp=datetime.now().isoformat(),
        path=req.url.path
    )

class StudentBase(BaseModel):
    full_name: str
    email: str
    major: str
    gpa: float

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[str] = None
    major: Optional[str] = None
    gpa: Optional[float] = None

