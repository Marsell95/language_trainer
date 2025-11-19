from django.contrib import admin
from .models import Word


@admin.register(Word)
class WordAdmin(admin.ModelAdmin):
    list_display = ("english", "ukrainian", "item_type")  # що показувати в списку
    list_filter = ("item_type",)  # фільтр праворуч
    search_fields = ("english", "ukrainian")  # пошук
