from django.db import models

# Create your models here.
from users.models import User_tb
from django.db import models


class DoctorProfile(models.Model):

    user = models.OneToOneField(
        User_tb,
        on_delete=models.CASCADE
    )

    specialization = models.CharField(max_length=100)

    experience = models.PositiveIntegerField()

    consultation_fee = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    available_from = models.TimeField()

    available_to = models.TimeField()

    def __str__(self):
        return self.user.username