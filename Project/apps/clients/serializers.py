from rest_framework import serializers
from .models import Reader

class ReaderSerializer(serializers.ModelSerializer):
    librarian_name = serializers.CharField(source="librarian.full_name", read_only=True)
    class Meta:
        model = Reader
        fields = ["id", "full_name", "phone", "email", "library_card", "birth_date", "librarian", "librarian_name"]

    def validate_phone(self, value):
        if Reader.objects.filter(phone=value).exclude(pk=self.instance.pk if self.instance else None).exists():
            raise serializers.ValidationError("Такой телефон уже есть")
        return value