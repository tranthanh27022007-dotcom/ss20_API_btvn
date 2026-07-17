from datetime import datetime
from typing import Any
from typing import Optional

from pydantic import BaseModel


class ApiResponse(BaseModel):
    statusCode: int
    message: str
    data: Any
    error: Optional[Any] = None
    timestamp: datetime
    path: str