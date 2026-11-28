from fastapi import FastAPI
from app.api.tasksapi import tasksrouter

app = FastAPI()
app.include_router(tasksrouter)

@app.get("/")
def index():
    return "Hello Fast API Welcome Back in juerny of AI Engineer"
