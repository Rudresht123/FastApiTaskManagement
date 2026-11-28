from fastapi import APIRouter
from app.dependencies import DbSession
from app.models.task import Task
from app.schemas.TasksRepsponse import TasksRepsponseList
from fastapi import Query

tasksrouter = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@tasksrouter.get("/", response_model=TasksRepsponseList)
def get_tasks(db: DbSession, limit: int = Query(10,ge=1,le=100), page: int = Query(1,ge=1)):

    offset = (page - 1) * limit

    tasks = (
        db.query(Task)
        .offset(offset)
        .limit(limit)
        .all()
    )

    total = db.query(Task).count()

    total_pages = (total + limit - 1) // limit

    return {
        "data": tasks,
        "pagination":{
        "total": total,
        "page": page,
        "limit": limit,
        "total_pages": total_pages
        }
    }