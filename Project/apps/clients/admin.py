from django.contrib import admin
from .models import Reader

@admin.register(Reader)
class ReaderAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone", "library_card", "librarian")
    search_fields = ("full_name", "phone")