"""A very small API, used to show Continuous Deployment."""
from datetime import datetime

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    """Say hello. Add or change a field here to see CD at work."""
    response = {
        "greeting": "Servus, griaß di!",  # This is a typical Bavarian greeting ;)
        #"timestamp": datetime.now(),
    }

    return response
