from fastapi import FastAPI, HTTPException ,status
from fastapi.middleware.cors import CORSMiddleware

from routes.tasks_view import router as task_router
from db_config import Base, engine, db_dependency

# Create all tables (only for development; in production use Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(task_router)


@app.get("/")
def root():
    return {"message": "Task API is running!"}