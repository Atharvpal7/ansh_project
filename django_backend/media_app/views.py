import requests
from django.shortcuts import render
from django.http import JsonResponse
from .models import MediaFile, Transcript
from .utils import generate_file_hash

FASTAPI_URL = "http://127.0.0.1:8001/transcribe"

def upload_page(request):
    return render(request, "upload.html")

def upload_media(request):
    if request.method == "POST":
        file = request.FILES["file"]
        file_hash = generate_file_hash(file)

        # Check duplicate
        existing = MediaFile.objects.filter(file_hash=file_hash).first()

        if existing:
            transcript = Transcript.objects.get(media=existing)
            return JsonResponse({
                "source": "database",
                "transcript": transcript.text
            })

        # Save file
        media = MediaFile.objects.create(
            file=file,
            file_hash=file_hash,
            file_type=file.content_type
        )

        # Send to FastAPI Whisper
        with open(media.file.path, "rb") as f:
            response = requests.post(
                FASTAPI_URL,
                files={"file": f}
            )

        transcript_text = response.json()["text"]

        Transcript.objects.create(
            media=media,
            text=transcript_text,
            status="completed"
        )

        return JsonResponse({
            "source": "whisper",
            "transcript": transcript_text
        })