from django.db import models


class Author(models.Model):
    name = models.CharField("Имя автора", max_length=255, unique=True)

    class Meta:
        verbose_name = "Автор"
        verbose_name_plural = "Авторы"

    def __str__(self):
        return self.name


class Genre(models.Model):
    name = models.CharField("Название", max_length=255, unique=True)

    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанры"

    def __str__(self):
        return self.name


class Publisher(models.Model):
    name = models.CharField("Название", max_length=255, unique=True)

    class Meta:
        verbose_name = "Издательство"
        verbose_name_plural = "Издательства"

    def __str__(self):
        return self.name


class Book(models.Model):
    author = models.ForeignKey(
        Author, on_delete=models.PROTECT,
        verbose_name="Автор",
    )
    genre = models.ForeignKey(
        Genre, on_delete=models.PROTECT,
        verbose_name="Жанр",
        null=True, blank=True,
    )
    publisher = models.ForeignKey(
        Publisher, on_delete=models.PROTECT,
        verbose_name="Издательство",
        null=True, blank=True,
    )
    title = models.CharField("Название", max_length=255)
    year = models.PositiveIntegerField("Год издания")
    isbn = models.CharField("ISBN", max_length=20, unique=True, blank=True, null=True)
    pages = models.PositiveIntegerField("Страниц", default=0)

    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"

    def __str__(self):
        return f"{self.author.name} — {self.title} ({self.year})"