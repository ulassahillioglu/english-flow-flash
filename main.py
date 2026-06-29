# Setup:
# 1. pip install -r requirements.txt
# 2. python seed.py
# 3. uvicorn main:app --host 0.0.0.0 --port 8000 (we will not run this yet)

from fastapi import FastAPI, Request, Query
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from database import init_db, get_words, get_word, get_adjacent_words, save_word_data, clear_word_data,get_completed_words
import json

app = FastAPI()

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Setup templates
templates = Jinja2Templates(directory="templates")

# Initialize database on startup
@app.on_event("startup")
async def startup():
    init_db()

# Redirect root to /words
@app.get("/")
async def root():
    return RedirectResponse(url="/words")

# List view
@app.get("/words")
async def words_list(
    request: Request,
    page: int = Query(1, ge=1),
    per_page: int = Query(50, ge=1, le=100),
    search: str = Query(""),
    tier: str = Query(""),
    type: str = Query("")
):
    words, total = get_words(page, per_page, search, tier, type)
    return templates.TemplateResponse(request, "list.html", {
    "words": words,
    "total": total,
    "page": page,
    "per_page": per_page,
    "search": search,
    "tier": tier,
    "type": type
})

@app.get("/completed")
async def completed_list(
    request: Request,
    page: int = Query(1, ge=1),
    per_page: int = Query(50, ge=1, le=100)
):
    words, total = get_completed_words(page, per_page)
    return templates.TemplateResponse(request, "completed.html", {
        "words": words,
        "total": total,
        "page": page,
        "per_page": per_page,
        "search": "",
        "tier": "",
        "type": ""
    })
# Word detail view
@app.get("/word/{word_id}")
async def word_detail(request: Request, word_id: int):
    word = get_word(word_id)
    prev_id, next_id = get_adjacent_words(word_id)
    return templates.TemplateResponse(request, "word.html", {
    "word": word,
    "prev_id": prev_id,
    "next_id": next_id
})

# Save word data
@app.post("/word/{word_id}/save")
async def save_word(request: Request, word_id: int):
    data = await request.json()
    save_word_data(word_id, data.get('input1', ''), data.get('input2', ''), data.get('input3', ''), data.get('notes', ''))
    return {"ok": True}

# Clear word data
@app.post("/word/{word_id}/clear")
async def clear_word(request: Request, word_id: int):
    clear_word_data(word_id)
    return {"ok": True}

# API endpoint
@app.get("/api/words")
async def api_words():
    words, _ = get_words(1, 1000, "", "", "")
    return [dict(w) for w in words]

#API endpoitn
@app.get("/api/completed")
async def completed_words():
    words, _ = get_completed_words(1, 500)
    return [dict(w) for w in words]