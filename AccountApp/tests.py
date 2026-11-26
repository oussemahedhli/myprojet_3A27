from django.test import TestCase
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta

from .models import Doctor, Patient


class AccountModelTests(TestCase):
    def test_patient_validators(self):
        patient = Patient(
            username='patient1',
            password='test-password',
            national_id='12345678',
            phone='12345678',
            birth_date=timezone.localdate() - timedelta(days=365),
        )
        patient.full_clean()

    def test_patient_rejects_invalid_national_id_and_birth_date(self):
        patient = Patient(
            username='patient2',
            national_id='12A45678',
            phone='1234567A',
            birth_date=timezone.localdate(),
        )
        with self.assertRaises(ValidationError):
            patient.full_clean()

    def test_doctor_does_not_have_birth_date_field(self):
        self.assertFalse(hasattr(Doctor, 'birth_date'))
