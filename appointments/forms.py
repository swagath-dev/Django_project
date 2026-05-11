from django import forms
from .models import App_tb


class AppointmentForm(forms.ModelForm):

    class Meta:

        model = App_tb

        fields = [
            'doctor',
            'appointment_date',
            'appointment_time',
            'notes'
        ]