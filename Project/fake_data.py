import os
import django
import random
from datetime import timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from faker import Faker
from apps.accounts.models import User
from apps.catalog.models import Author, Genre, Publisher, Book
from apps.clients.models import Reader
from apps.orders.models import Loan

fake = Faker('ru_RU')

def generate_fake_data():
    print("Начинаем заполнение...")

    Loan.objects.all().delete()
    Book.objects.all().delete()
    Reader.objects.all().delete()
    Author.objects.all().delete()
    Genre.objects.all().delete()
    Publisher.objects.all().delete()
    
    User.objects.filter(is_superuser=False).delete()

    # Библиотекарь
    librarian = User.objects.create_user(
        username="librarian1",
        password="password123",
        full_name="Иванова Мария Петровна",
        role=User.Role.LIBRARIAN
    )

    #  Бухгалтер
    accountant = User.objects.create_user(
        username="accountant1",
        password="password123",
        full_name="Сидорова Анна Ивановна",
        role=User.Role.ACCOUNTANT
    )
    
    # Руководитель проекта
    manager = User.objects.create_user(
        username="manager1",
        password="password123",
        full_name="Петров Сергей Николаевич",
        role=User.Role.PROJECT_MANAGER
    )
    
    genres = []
    for g_name in ["Фантастика", "Детектив", "Роман", "Ужасы", "Фэнтези"]:
        g = Genre.objects.create(name=g_name)
        genres.append(g)

    publishers = []
    for _ in range(5):
        p = Publisher.objects.create(name=fake.company())
        publishers.append(p)

    authors = []
    for _ in range(10):
        a = Author.objects.create(name=fake.name())
        authors.append(a)

    books = []
    for _ in range(30):
        b = Book.objects.create(
            title=fake.catch_phrase(),
            author=random.choice(authors),
            genre=random.choice(genres),
            publisher=random.choice(publishers),
            year=random.randint(1950, 2024),
            pages=random.randint(100, 1000),
            isbn=fake.isbn13()
        )
        books.append(b)

    readers = []
    for _ in range(10):
        r = Reader.objects.create(
            full_name=fake.name(),
            phone=fake.unique.phone_number()[:20],
            email=fake.email(),
            library_card=fake.unique.random_int(min=1000, max=9999),
            birth_date=fake.date_of_birth(minimum_age=10, maximum_age=80),
            librarian=librarian
        )
        readers.append(r)

    for _ in range(15):
        issued_at = fake.date_between(start_date='-30d', end_date='today')
        
        Loan.objects.create(
            book=random.choice(books),
            reader=random.choice(readers),
            librarian=librarian,
            issued_at=issued_at,
            due_date=issued_at + timedelta(days=14),
            returned_at=None
        )

    print("ГОТОВО!")

if __name__ == '__main__':
    generate_fake_data()