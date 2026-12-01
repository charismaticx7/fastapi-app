from fastapi import FastAPI

from routers import items, users, profiles

from database import Base, engine
import models  # noqa: F401  -- registers models with Base.metadata

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/")
def read_root():
    return {"hello": "from-compose"}


app.include_router(items.router)
app.include_router(users.router)
app.include_router(profiles.router)
