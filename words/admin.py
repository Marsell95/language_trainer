from django.contrib import admin
from .models import Word


def set_direction_eu(modeladmin, request, queryset):
    queryset.update(direction="eu")


set_direction_eu.short_description = "Встановити напрямок English → Ukrainian"


def set_direction_ue(modeladmin, request, queryset):
    queryset.update(direction="ue")


set_direction_ue.short_description = "Встановити напрямок Ukrainian → English"


@admin.register(Word)
class WordAdmin(admin.ModelAdmin):
    list_display = ("english", "ukrainian", "item_type", "direction")
    list_filter = ("item_type", "direction")
    search_fields = ("english", "ukrainian")
    actions = [set_direction_eu, set_direction_ue]
