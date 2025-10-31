from fastapi import FastAPI
from routers import upload, extract, diagram, chat


app = FastAPI()
app.include_router(upload.router)
app.include_router(extract.router)

