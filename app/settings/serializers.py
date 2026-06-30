from rest_framework import serializers

from app.settings.models import Category

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = (
            "name", "image"
        )