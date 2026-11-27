from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import *
from .api_views import (
    HistoryDeleteView,
    HistoryListView,
    RegisterView,
    TranslateAPIView,
)

urlpatterns = [
    path('', home, name='home'),  # Keep whatever existing home route you had here
    path('api/register/', RegisterView.as_view(), name='api_register'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/translate/', TranslateAPIView.as_view(), name='api_translate'),
    path('api/history/', HistoryListView.as_view(), name='api_history'),
    path('api/history/<int:pk>/', HistoryDeleteView.as_view(), name='api_history_delete'),
]