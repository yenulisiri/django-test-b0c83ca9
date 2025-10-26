from django.urls import path
from . import views

urlpatterns = [
    path('calculate/', views.CalculateAPIView.as_view(), name='calculate'),
    path('calculate/<int:pk>/', views.CalculationDetailAPIView.as_view(), name='calculation-detail'),
    path('clear/', views.ClearCalculationsAPIView.as_view(), name='clear-calculations'),
]