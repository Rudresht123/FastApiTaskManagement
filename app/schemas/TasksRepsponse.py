from datetime import datetime
from pydantic import BaseModel , ConfigDict
from app.schemas.Pagination import PaginationResponse
class TasksRepsponse(BaseModel):
    id:int
    title:str
    description:str | None
    status:str
    completed_at : datetime | None = None
    created_at : datetime
    updated_at : datetime
    deleted_at : datetime | None = None

    model_config = ConfigDict(
        from_attribute=True
    )

class TasksRepsponseList(BaseModel):
    data:list[TasksRepsponse]
    pagination:PaginationResponse