# language_trainer/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.views.static import serve
from rest_framework.routers import DefaultRouter
from words.views import WordViewSet  # ← ТІЛЬКИ ЦЕ!

router = DefaultRouter()
router.register(r"words", WordViewSet, basename="word")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    # Статичні сторінки
    path(
        "", serve, {"document_root": settings.STATICFILES_DIRS[0], "path": "game.html"}
    ),
    path(
        "settings/",
        serve,
        {"document_root": settings.STATICFILES_DIRS[0], "path": "settings.html"},
    ),
    path(
        "settings/add/",
        serve,
        {"document_root": settings.STATICFILES_DIRS[0], "path": "settings/add.html"},
    ),
    path(
        "settings/manage/",
        serve,
        {"document_root": settings.STATICFILES_DIRS[0], "path": "settings/manage.html"},
    ),
    # Якщо є інші HTML-файли в static/
    path("static/<path:path>", serve, {"document_root": settings.STATICFILES_DIRS[0]}),
]
