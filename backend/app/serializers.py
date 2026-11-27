from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Translation

ALLOWED_LANGUAGES = [
    "en", "es", "fr", "de", "it", "pt", "ru", "ja", "ko", "zh", "ar", "hi", "ta", "te"
]

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ("id", "username", "email", "password")

    def create(self, validated_data):
        return User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email", ""),
            password=validated_data["password"],
        )

class TranslateRequestSerializer(serializers.Serializer):
    text = serializers.CharField(max_length=5000, allow_blank=False)
    target_lang = serializers.ChoiceField(choices=ALLOWED_LANGUAGES)

class TranslationHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Translation
        fields = ("id", "source_text", "translated_text", "target_lang", "created_at")