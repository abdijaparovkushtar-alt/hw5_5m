from django.db import models

class Category(models.Model):
    name = models.CharField(
        max_length=155,
        verbose_name="Название"
    )
    image = models.ImageField(
        upload_to="category",
        verbose_name="Фото"
    )

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Категория"
        verbose_name = "Категорий"
