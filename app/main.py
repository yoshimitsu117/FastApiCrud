from fastapi import FastAPI
from routes.users import router
from db.base import Base
from db.session import engine


#Create an instance of fast api class and assign it to a variable

app = FastAPI(title="FastAPI CRUD API")
Base.metadata.create_all(bind=engine)
app.include_router(router)