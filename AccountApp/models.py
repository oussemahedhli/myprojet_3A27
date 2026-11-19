from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models
from django.utils import timezone


phone_validator = RegexValidator(r'^\d{8}$', 'The phone number must contain exactly 8 digits.')
cin_validator = RegexValidator(r'^\d{8}$', 'The CIN must contain exactly 8 digits.')


def validate_past_date(value):
    if value and value >= timezone.localdate():
        raise ValidationError('The birth date must be before today.')


class User(AbstractUser):
    pass


class Specialty(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = 'specialties'

    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)],
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    birth_date = models.DateField(validators=[validate_past_date])
    specialties = models.ManyToManyField(Specialty, related_name='doctors')

    def __str__(self):
        return f'Dr. {self.first_name} {self.last_name}'


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[cin_validator],
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    birth_date = models.DateField(validators=[validate_past_date])

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
