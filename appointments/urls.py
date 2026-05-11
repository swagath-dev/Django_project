from django.urls import path
from . import views


urlpatterns = [

    path(
        'book-appointment/',
        views.book_appointment_view,
        name='book-appointment'
    ),path(
    'doctor-appointments/',
    views.doctor_appointments_view,
    name='doctor_appointments'
),

]