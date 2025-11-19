from django.shortcuts import render
from django.views.generic import TemplateView
from rest_framework import serializers, viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from words.models import Word
import random

from rest_framework.decorators import api_view


class WordSerializer(serializers.ModelSerializer):
    class Meta:
        model = Word
        fields = ["id", "english", "ukrainian", "item_type"]


class WordViewSet(viewsets.ViewSet):
    def list(self, request):
        # Повертає одне випадкове слово/речення
        queryset = Word.objects.all()
        item = random.choice(queryset)
        serializer = WordSerializer(item)
        return Response(serializer.data)


@action(detail=False, methods=["post"], url_path="check/")  # ← саме так!
def check(self, request):
    user_answer = request.data.get("answer", "").strip().lower()
    item_id = request.data.get("id")

    try:
        item = Word.objects.get(id=item_id)
        correct = item.ukrainian.strip().lower() == user_answer
        return Response({"correct": correct, "correct_answer": item.ukrainian})
    except Word.DoesNotExist:
        return Response({"correct": False})


@api_view(["POST"])
def check_word(request):
    # Отримуємо відповідь від користувача
    user_answer = request.data.get("answer", "").strip().lower()
    item_id = request.data.get("id")

    try:
        item = Word.objects.get(id=item_id)
        correct = item.ukrainian.strip().lower() == user_answer
        return Response({"correct": correct, "correct_answer": item.ukrainian})
    except Word.DoesNotExist:
        return Response({"correct": False})


# === Частина 2: Відображення гри ===
class GameView(TemplateView):
    template_name = (
        "words/index.html"  # або "words/index.html" — залежно від структури папок
    )
