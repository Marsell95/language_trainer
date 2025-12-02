# words/views.py
import random
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.serializers import ModelSerializer  # ← додано
from words.models import Word


# Серіалізатор
class WordSerializer(ModelSerializer):
    class Meta:
        model = Word
        fields = ["id", "english", "ukrainian", "item_type", "direction"]


# Весь API в одному ViewSet
class WordViewSet(viewsets.ViewSet):

    # GET /api/words/ — випадкове слово для гри
    def list(self, request):
        direction = request.query_params.get("direction", "eu")

        queryset = Word.objects.filter(direction=direction)
        if not queryset.exists():
            queryset = Word.objects.all()
        if not queryset.exists():
            return Response({"error": "База порожня"}, status=404)

        item = random.choice(queryset)

        if direction == "ue":
            data = {
                "id": item.id,
                "question": item.ukrainian,
                "direction": "ue",
                "expected": item.english.strip().lower(),
            }
        else:
            data = {
                "id": item.id,
                "question": item.english,
                "direction": "eu",
                "expected": item.ukrainian.strip().lower(),
            }
        return Response(data)

    # POST /api/words/add/ — додати слово
    @action(detail=False, methods=["post"])
    def add(self, request):
        english = request.data.get("english", "").strip()
        ukrainian = request.data.get("ukrainian", "").strip()
        direction = request.data.get("direction", "eu")

        if not english or not ukrainian:
            return Response({"error": "Обидва поля обов’язкові"}, status=400)

        if Word.objects.filter(
            english__iexact=english, ukrainian__iexact=ukrainian
        ).exists():
            return Response({"error": "Така пара вже існує"}, status=400)

        Word.objects.create(
            english=english,
            ukrainian=ukrainian,
            direction=direction,
            item_type="sentence" if " " in english.strip() else "word",
        )
        return Response({"success": "Додано!"})

    # GET /api/words/all/ — всі слова (експорт + manage)
    @action(detail=False, methods=["get"], url_path="all")
    def all(self, request):
        words = Word.objects.values(
            "id", "english", "ukrainian", "direction", "item_type"
        )
        return Response(list(words))

    # DELETE /api/words/5/ — видалити одне слово
    def destroy(self, request, pk=None):
        try:
            word = Word.objects.get(pk=pk)
            word.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Word.DoesNotExist:
            return Response({"error": "Не знайдено"}, status=status.HTTP_404_NOT_FOUND)

    # POST /api/words/check/ — перевірка відповіді
    @action(detail=False, methods=["post"], url_path="check/?")
    def check(self, request):
        user_answer = request.data.get("answer", "").strip().lower()
        item_id = request.data.get("id")
        direction = request.data.get("direction", "eu")

        try:
            item = Word.objects.get(id=item_id)
            if direction == "ue":
                correct = item.english.strip().lower() == user_answer
                correct_answer = item.english
            else:
                correct = item.ukrainian.strip().lower() == user_answer
                correct_answer = item.ukrainian

            return Response({"correct": correct, "correct_answer": correct_answer})
        except Word.DoesNotExist:
            return Response(
                {"correct": False, "error": "Слово не знайдено"}, status=404
            )
