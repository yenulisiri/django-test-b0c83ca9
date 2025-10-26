from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculateAPIView(APIView):

    def post(self, request):
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']
            operation = serializer.validated_data['operation']

            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                result = num1 / num2
            else:
                return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

            serializer.validated_data['result'] = result
            serializer.save(result=result)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        calculations = Calculation.objects.all()
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)

class CalculationDetailAPIView(APIView):

    def get_object(self, pk):
        try:
            return Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            return None

    def get(self, request, pk):
        calculation = self.get_object(pk)
        if calculation:
            serializer = CalculationSerializer(calculation)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        calculation = self.get_object(pk)
        if not calculation:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = CalculationSerializer(calculation, data=request.data)
        if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']
            operation = serializer.validated_data['operation']

            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                result = num1 / num2
            else:
                return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

            serializer.validated_data['result'] = result
            serializer.save(result=result)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        calculation = self.get_object(pk)
        if not calculation:
            return Response(status=status.HTTP_404_NOT_FOUND)
        calculation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class ClearCalculationsAPIView(APIView):
    def post(self, request):
        Calculation.objects.all().delete()
        return Response({"message": "All calculations cleared."}, status=status.HTTP_204_NO_CONTENT)