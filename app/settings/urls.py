from django.urls import path

from app.settings.views import CategoryAPIView, CategoryCreateAPIView

urlpatterns = [
    path("category-list", CategoryAPIView.as_view(), name="category-list"),
    path("category-create", CategoryCreateAPIView.as_view(), name="category-create"),
]
