from rest_framework import serializers
from .models import Loan

class LoanSerializer(serializers.ModelSerializer):
    reader_name = serializers.CharField(source="reader.full_name", read_only=True)
    book_title = serializers.CharField(source="book.title", read_only=True)
    class Meta:
        model = Loan
        fields = ["id", "reader", "reader_name", "book", "book_title", "librarian", "issued_at", "due_date", "returned_at", "comment"]
        read_only_fields = ["librarian", "issued_at", "returned_at"]