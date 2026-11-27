from django.db import models
from django.conf import settings


class Reader(models.Model):
    full_name = models.CharField("ФИО", max_length=255)
    phone = models.CharField("Телефон", max_length=20, unique=True)
    email = models.EmailField("Email", blank=True)
    library_card = models.CharField("Номер билета", max_length=20, unique=True)
    birth_date = models.DateField("Дата рождения", null=True, blank=True)
    librarian = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        verbose_name="Библиотекарь",
    )

    class Meta:
        verbose_name = "Читатель"
        verbose_name_plural = "Читатели"

    def __str__(self):
        return f"{self.full_name} ({self.library_card})"