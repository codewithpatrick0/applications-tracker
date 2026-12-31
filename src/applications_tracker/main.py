from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

from applications_tracker.routers.applications import application_router

app = FastAPI()
app.include_router(application_router)


@app.get("/", response_class=PlainTextResponse)
def say_hello():
    return "Hello ApplicationsTracker"
