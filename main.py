from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from gtts import gTTS
import os

app = FastAPI()

# create audio folder
if not os.path.exists("audio"):
    os.makedirs("audio")

# mount folders
app.mount("/audio", StaticFiles(directory="audio"), name="audio")
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "audio_file": None})


@app.post("/generate", response_class=HTMLResponse)
async def generate_voice(request: Request, username: str = Form(...), userid: str = Form(...)):

    text = f"Hi {username}, welcome to closyng.ai"

    filename = f"audio_{userid}.mp3"
    filepath = f"audio/{filename}"

    tts = gTTS(text)
    tts.save(filepath)

    return templates.TemplateResponse(
        "index.html",
        {"request": request, "audio_file": filepath, "username": username}
    )