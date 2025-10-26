from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_creation(self):
        """Test creating a Calculation instance."""
        calculation = Calculation.objects.create(
            num1=10.5,
            num2=5.2,
            operation='+',
            result=15.7
        )
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 5.2)
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, 15.7)

    def test_calculation_string_representation(self):
        """Test the __str__ method of the Calculation model."""
        calculation = Calculation.objects.create(
            num1=7.0,
            num2=3.0,
            operation='-',
            result=4.0
        )
        self.assertEqual(str(calculation), "7.0 - 3.0 = 4.0")

    def test_calculation_validation(self):
        """Test model field validation."""
        calculation = Calculation(num1=5.0, num2=0.0, operation='/')