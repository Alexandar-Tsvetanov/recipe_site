from django.core.validators import MinValueValidator
from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField("Име", max_length=100)

    class Meta:
        verbose_name="категория"
        verbose_name_plural="категории"

    def __str__(self):
        return self.name

class Recipe(models.Model):
    title = models.CharField("заглавие", max_length=200)
    ingredients = models.CharField("съставки", max_length= 500)
    cooking_time = models.IntegerField("време за готвене (мин)", validators=[MinValueValidator(1)])
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="recipes", verbose_name="категория")



