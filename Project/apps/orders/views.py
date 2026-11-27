from rest_framework import viewsets, filters
from .models import Loan
from .serializers import LoanSerializer

class LoanViewSet(viewsets.ModelViewSet):
    queryset = Loan.objects.all()
    serializer_class = LoanSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["reader__full_name", "book__title"]

    def perform_create(self, serializer):
        serializer.save(librarian=self.request.user)