from django.db import models
from django.conf import settings
from apps.catalog.models import Book
from apps.clients.models import Reader


class Loan(models.Model):
    reader = models.ForeignKey(
        Reader, on_delete=models.CASCADE,
        verbose_name="Читатель",
    )
    book = models.ForeignKey(
        Book, on_delete=models.PROTECT,
        verbose_name="Книга",
    )
    librarian = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
        verbose_name="Библиотекарь",
    )
    issued_at = models.DateField("Дата выдачи", auto_now_add=True)
    due_date = models.DateField("Вернуть до", null=True, blank=True)
    returned_at = models.DateField("Дата возврата", null=True, blank=True)
    comment = models.TextField("Комментарий", blank=True)

    class Meta:
        verbose_name = "Выдача"
        verbose_name_plural = "Выдачи"

    def __str__(self):
        return f"Выдача #{self.pk} — {self.book.title} ({self.reader.full_name})"