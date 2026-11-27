from django.contrib import admin
from .models import Loan

@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ("id", "reader", "book", "issued_at", "due_date", "returned_at")
    search_fields = ("reader__full_name", "book__title")