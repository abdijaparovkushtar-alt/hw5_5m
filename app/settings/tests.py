from io import BytesIO

from PIL import Image
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APITestCase

from app.settings.models import Category


class CategoryViewSetTests(APITestCase):
    def _create_image(self):
        image = Image.new("RGB", (1, 1), "white")
        buffer = BytesIO()
        image.save(buffer, format="JPEG")
        return SimpleUploadedFile(
            "category.jpg",
            buffer.getvalue(),
            content_type="image/jpeg"
        )

    def test_category_crud_flow(self):
        url = "/api/v1/category/"
        create_response = self.client.post(
            url,
            {"name": "New category", "image": self._create_image()},
            format="multipart"
        )

        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        self.assertIn("id", create_response.data)

        category = Category.objects.get(id=create_response.data["id"])
        self.assertEqual(category.name, "New category")

        retrieve_response = self.client.get(f"{url}{category.id}/")
        self.assertEqual(retrieve_response.status_code, status.HTTP_200_OK)
        self.assertEqual(retrieve_response.data["name"], "New category")

        update_response = self.client.patch(
            f"{url}{category.id}/",
            {"name": "Updated category"},
            format="multipart"
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)

        category.refresh_from_db()
        self.assertEqual(category.name, "Updated category")

        delete_response = self.client.delete(f"{url}{category.id}/")
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Category.objects.filter(id=category.id).exists())