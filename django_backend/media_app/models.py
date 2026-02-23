from django.db import models

class MediaFile(models.Model):
    file = models.FileField(upload_to="uploads/")
    file_hash = models.CharField(max_length=64, unique=True)
    file_type = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

class Transcript(models.Model):
    media = models.OneToOneField(MediaFile, on_delete=models.CASCADE)
    text = models.TextField()
    status = models.CharField(max_length=20, default="processing")
    created_at = models.DateTimeField(auto_now_add=True)