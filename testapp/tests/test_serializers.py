from django.test import TestCase
from rest_framework.exceptions import ValidationError
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):

    def test_calculation_serializer_valid_data(self):
        """Test serializer with valid data."""
        data = {
            'num1': 10.0,
            'num2': 5.0,
            'operation': '+',
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        validated_data = serializer.validated_data
        self.assertEqual(validated_data['num1'], 10.0)
        self.assertEqual(validated_data['num2'], 5.0)
        self.assertEqual(validated_data['operation'], '+')

    def test_calculation_serializer_invalid_data_division_by_zero(self):
        """Test serializer with invalid data (division by zero)."""
        data = {
            'num1': 10.0,
            'num2': 0.0,
            'operation': '/',
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors) #Ensure a non_field_error exists
        self.assertEqual(serializer.errors['non_field_errors'][0], 'Cannot divide by zero.') #Check non_field_error content

    def test_calculation_serializer_invalid_operation_choice(self):
        """Test serializer with invalid operation character."""
        data = {
            'num1': 10.0,
            'num2': 5.0,
            'operation': 'x',  # Invalid operation
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operation', serializer.errors)

    def test_calculation_serializer_no_num2(self):
        data = {
            'num1': 10.0,
            'operation': '+',
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num2', serializer.errors)

    def test_calculation_serializer_no_operation(self):
        data = {
            'num1': 10.0,
            'num2': 5.0,
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operation', serializer.errors)

    def test_calculation_serializer_string_num1(self):
        data = {
            'num1': 'abc',
            'num2': 5.0,
            'operation': '+',
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)