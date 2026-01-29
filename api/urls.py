from django.urls import path
from .views import saludo, personas

urlpatterns = [
    path('saludo/', saludo),
    path('personas/', personas),
]
