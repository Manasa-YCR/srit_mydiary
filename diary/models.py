from django.conf import settings
from django.db import models


class DiaryEntry(models.Model):
    MOOD_CHOICES = [
        ("Happy", "Happy"),
        ("Sad", "Sad"),
        ("Excited", "Excited"),
        ("Calm", "Calm"),
        ("Thoughtful", "Thoughtful"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    title = models.CharField(max_length=200)
    content = models.TextField()
    mood = models.CharField(max_length=10, choices=MOOD_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
