from django.test import TestCase
from rest_framework.test import APIClient
from .models import Author, Book

class CatalogAPITest(TestCase):
    def setUp(self):
        # Создаем тестовые данные перед каждым тестом
        self.client = APIClient()
        self.author = Author.objects.create(name="Тестовый Автор")
        self.book = Book.objects.create(
            title="Тестовая Книга", 
            author=self.author, 
            year=2024
        )

    def test_book_list_api(self):
        # Проверяем, что API возвращает 200 и содержит нашу книгу
        response = self.client.get('/api/books/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Тестовая Книга")

    def test_author_creation(self):
        # Проверяем, что автор создался
        self.assertEqual(self.author.name, "Тестовый Автор")