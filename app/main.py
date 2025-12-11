from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from app.controller_layer.book_controller import router as book_router
from app.controller_layer.author_controller import router as author_router
from app.controller_layer.member_controller import router as member_router

app = FastAPI(title="The update Of Library CRUD with Mongo and FastAPI")

app.include_router(book_router)
app.include_router(author_router)
app.include_router(member_router)

# Serve static files (HTML, CSS, JS)
client_dir = Path(__file__).parent / "client_layer"
if client_dir.exists():
    app.mount("/", StaticFiles(directory=client_dir, html=True), name="static")

@app.get("/api/")
def root():
    return {"message": "Welcome to Library API – Use /docs to test!"}