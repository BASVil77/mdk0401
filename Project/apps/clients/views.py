from rest_framework import viewsets, filters
from .models import Reader
from .serializers import ReaderSerializer

class ReaderViewSet(viewsets.ModelViewSet):
    queryset = Reader.objects.all()
    serializer_class = ReaderSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["full_name", "phone", "library_card"]