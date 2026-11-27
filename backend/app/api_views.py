from django.contrib.auth.models import User
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Translation
from .serializers import (
    RegisterSerializer,
    TranslateRequestSerializer,
    TranslationHistorySerializer,
)
from .services import translate_text

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class TranslateAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = TranslateRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        text = serializer.validated_data["text"]
        target_lang = serializer.validated_data["target_lang"]

        translated_text, text_hash, from_cache = translate_text(text, target_lang)

        if request.user.is_authenticated:
            Translation.objects.create(
                user=request.user,
                source_text=text,
                translated_text=translated_text,
                target_lang=target_lang,
                text_hash=text_hash,
            )
        elif not from_cache:
            Translation.objects.create(
                user=None,
                source_text=text,
                translated_text=translated_text,
                target_lang=target_lang,
                text_hash=text_hash,
            )

        return Response(
            {
                "source_text": text,
                "translated_text": translated_text,
                "target_lang": target_lang,
                "cached": from_cache,
            },
            status=status.HTTP_200_OK,
        )

class HistoryListView(generics.ListAPIView):
    serializer_class = TranslationHistorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Translation.objects.filter(user=self.request.user)

class HistoryDeleteView(generics.DestroyAPIView):
    serializer_class = TranslationHistorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Translation.objects.filter(user=self.request.user)