from django.test import TestCase
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta

from AccountApp.models import Doctor, Patient
from .models import Appointment


class AppointmentModelTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create_user(
            username='doctor1',
            license_number='123456',
            phone='12345678',
        )
        self.patient = Patient.objects.create_user(
            username='patient1',
            national_id='12345678',
            phone='12345678',
            birth_date=timezone.localdate() - timedelta(days=3650),
        )

    def test_future_appointment_passes_clean(self):
        appointment = Appointment(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() + timedelta(days=1),
            reason='Consultation',
        )
        appointment.full_clean()

    def test_past_unchanged_appointment_remains_editable(self):
        appointment = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() - timedelta(days=1),
            reason='Past consultation',
        )
        appointment.reason = 'Add prescription notes'
        appointment.clean()
