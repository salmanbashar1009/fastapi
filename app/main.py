import utils.http_session
import utils.transport
import utils.session
from fastapi import FastAPI
from . routers import course, user, auth
from . import models
from . database import engine

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

app.include_router(course.router)
app.include_router(user.router)
app.include_router(auth.router)