from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Task Tracker is running!"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/tasks")
def get_tasks():
    return {
        "tasks": [
            {
                "id": 1,
                "title": "Learn DevOps",
                "status": "pending"
            }
        ]
    }