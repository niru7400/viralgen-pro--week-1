from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import shutil
import os
import time

app = FastAPI()

templates = Jinja2Templates(directory="templates")

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/outputs", StaticFiles(directory="outputs"), name="outputs")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/generate", response_class=HTMLResponse)
async def generate(request: Request, file: UploadFile = File(...), product_name: str = Form(...)):

    file_path = f"{UPLOAD_FOLDER}/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    script = f"""
🔥 Introducing {product_name}!

✔ High Quality  
✔ Best Price  
✔ Limited Offer  

👉 Buy Now & Upgrade Your Lifestyle!
"""

    output_file = f"{OUTPUT_FOLDER}/ad_{int(time.time())}.jpg"
    shutil.copy(file_path, output_file)

    return templates.TemplateResponse("index.html", {
        "request": request,
        "script": script,
        "image": output_file
    })
