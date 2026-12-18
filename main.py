from fastapi import FastAPI, Request
import uvicorn
from models import Base
import os
import sys
from database import engine
from routers import auth, todos, admin, user
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles


app = FastAPI(description="API for managing todos and user authentication", title="Todo API", version="1.0")

Base.metadata.create_all(bind=engine)
templates = Jinja2Templates(directory="TodoApp/templates")
app.mount("/static", StaticFiles(directory="TodoApp/static"), name="static")



@app.get("/")
def test(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html"
    )


@app.get("/healthy/")
def health_check():
    return {'status': 'healthy'}

app.include_router(auth.router)
app.include_router(admin.router)
app.include_router(todos.router)
app.include_router(user.router)



"""
-------------------------------- RUN APP -----------------------------
"""

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
