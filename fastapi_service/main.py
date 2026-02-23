from fastapi import FastAPI, UploadFile, File
import whisper
import shutil
import os

app = FastAPI()

model = whisper.load_model("base")  # lightweight model

UPLOAD_DIR = "temp"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = model.transcribe(file_path)

    return {
        "text": result["text"]
    }