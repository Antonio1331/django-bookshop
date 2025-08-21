from django.db import models

from django.db import models
from django.utils.text import slugify

class Genre(models.Model):
    name = models.CharField("Nomi (Janr)", max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        verbose_name = "Janr"
        verbose_name_plural = "Janrlar"
        ordering = ["name"]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        return super().save(*args, **kwargs)


class Book(models.Model):
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, related_name='books', verbose_name="Janr")
    title = models.CharField("Sarlavha", max_length=200)
    author = models.CharField("Muallif", max_length=120, blank=True)
    description = models.TextField("Tavsif", blank=True)
    price = models.DecimalField("Narx", max_digits=10, decimal_places=2, default=0)
    cover = models.ImageField("Muqova", upload_to='covers/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    available = models.BooleanField("Mavjud", default=True)

    class Meta:
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar"
        ordering = ['-created_at']

    def __str__(self):
        return self.title
