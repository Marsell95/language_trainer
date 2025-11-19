"""
URL configuration for language_trainer project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

# language_trainer/urls.py
from django.contrib import admin
from django.urls import path, include
from django.views.static import serve
from django.conf import settings
from rest_framework.routers import DefaultRouter
from words.views import WordViewSet, check_word

# Обов’язково імпортуємо WordViewSet
from words.views import WordViewSet

# Створюємо роутер і реєструємо наш API
router = DefaultRouter()
router.register(r"words", WordViewSet, basename="word")  # ← тут БЕЗ "api/" всередині!

urlpatterns = [
    path("admin/", admin.site.urls),
    # API тепер доступне за /api/words/
    path("api/", include(router.urls)),
    path("api/words/", include(router.urls)),
    path("api/words/check/", check_word, name="check_word"),
    # Головна сторінка — твій index.html
    path(
        "",
        lambda request: serve(
            request, "index.html", document_root=settings.STATICFILES_DIRS[0]
        ),
    ),
]


# Якщо ще є інші static — залишаємо
if settings.DEBUG:
    urlpatterns += [
        path(
            "static/<path:path>", serve, {"document_root": settings.STATICFILES_DIRS[0]}
        ),
    ]
