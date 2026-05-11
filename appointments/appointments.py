from .import views
from django.urls import path


path(
    'api/appointments/',
    views.App_ListAPIView.as_view(),
    name='api_appointments'
),