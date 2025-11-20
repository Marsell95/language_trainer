from django.db import models


class Word(models.Model):
    TYPE_CHOICES = (
        ("word", "Слово"),
        ("sentence", "Речення"),
    )

    english = models.CharField(max_length=500)
    ukrainian = models.CharField(max_length=500)
    item_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default="word")

    def __str__(self):
        return f"{self.english} → {self.ukrainian}"

    # НОВЕ ПОЛЕ — напрямок
    direction = models.CharField(
        max_length=3,
        choices=(("eu", "English → Ukrainian"), ("ue", "Ukrainian → English")),
        default="eu",
    )
