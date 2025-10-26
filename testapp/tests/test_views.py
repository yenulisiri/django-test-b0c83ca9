from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()

    def test_calculate_api_view_addition(self):
        """Test POST request to calculate addition."""
        url = reverse('calculate')
        data = {'num1': 5.5, 'num2': 3.2, 'operation': '+'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 8.7)

    def test_calculate_api_view_subtraction_negative(self):
        """Test POST request to calculate subtraction with negative operands."""
        url = reverse('calculate')
        data = {'num1': -10.0, 'num2': 5.5, 'operation': '-'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -15.5)

    def test_calculate_api_view_invalid_operation(self):
        """Test POST request with invalid operation."""
        url = reverse('calculate')
        data = {'num1': 5.0, 'num2': 3.0, 'operation': 'x'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data, {'error': 'Invalid operation'})

    def test_calculate_api_view_division_by_zero(self):
        """Test POST request with division by zero."""
        url = reverse('calculate')
        data = {'num1': 10.0, 'num2': 0.0, 'operation': '/'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['non_field_errors'][0], 'Cannot divide by zero.')

    def test_calculate_api_view_missing_num2(self):
        """Test POST request with division by zero."""
        url = reverse('calculate')
        data = {'num1': 10.0, 'operation': '/'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_calculate_api_view_string_num1(self):
        """Test POST request with division by zero."""
        url = reverse('calculate')
        data = {'num1': 'abc', 'num2': 5.0, 'operation': '/'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_calculate_api_view_get(self):
        """Test GET request to list all calculations."""
        Calculation.objects.create(num1=10.0, num2=5.0, operation='+', result=15.0)
        Calculation.objects.create(num1=7.0, num2=3.0, operation='-', result=4.0)
        url = reverse('calculate')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_calculation_detail_api_view_get_success(self):
        """Test GET request to retrieve a single calculation."""
        calculation = Calculation.objects.create(num1=10.0, num2=5.0, operation='+', result=15.0)
        url = reverse('calculation-detail', args=[calculation.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 10.0)
        self.assertEqual(response.data['num2'], 5.0)
        self.assertEqual(response.data['operation'], '+')
        self.assertEqual(response.data['result'], 15.0)

    def test_calculation_detail_api_view_get_not_found(self):
        """Test GET request to retrieve a non-existent calculation."""
        url = reverse('calculation-detail', args=[999])  # Non-existent ID
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_calculation_detail_api_view_put_success(self):
        """Test PUT request to update a calculation."""
        calculation = Calculation.objects.create(num1=10.0, num2=5.0, operation='+', result=15.0)
        url = reverse('calculation-detail', args=[calculation.id])
        data = {'num1': 20.0, 'num2': 10.0, 'operation': '*'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 20.0)
        self.assertEqual(response.data['num2'], 10.0)
        self.assertEqual(response.data['operation'], '*')
        self.assertEqual(response.data['result'], 200.0)  # Updated result

    def test_calculation_detail_api_view_put_not_found(self):
        """Test PUT request to update a non-existent calculation."""
        url = reverse('calculation-detail', args=[999])  # Non-existent ID
        data = {'num1': 20.0, 'num2': 10.0, 'operation': '*'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_calculation_detail_api_view_delete_success(self):
        """Test DELETE request to delete a calculation."""
        calculation = Calculation.objects.create(num1=10.0, num2=5.0, operation='+', result=15.0)
        url = reverse('calculation-detail', args=[calculation.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Calculation.objects.filter(id=calculation.id).exists())

    def test_calculation_detail_api_view_delete_not_found(self):
        """Test DELETE request to delete a non-existent calculation."""
        url = reverse('calculation-detail', args=[999])  # Non-existent ID
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_clear_calculations_api_view_post(self):
        """Test POST request to clear all calculations."""
        Calculation.objects.create(num1=10.0, num2=5.0, operation='+', result=15.0)
        Calculation.objects.create(num1=7.0, num2=3.0, operation='-', result=4.0)
        url = reverse('clear-calculations')
        response = self.client.post(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)