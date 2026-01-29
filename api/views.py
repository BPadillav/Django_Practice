from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Persona
import json

def saludo(request):
    return JsonResponse({"mensaje": "API funcionando correctamente"})

@csrf_exempt
def personas(request):
    if request.method == 'GET':
        data = list(Persona.objects.values())
        return JsonResponse(data, safe=False)

    if request.method == 'POST':
        body = json.loads(request.body)
        persona = Persona.objects.create(
            nombre=body['nombre'],
            edad=body['edad']
        )
        return JsonResponse({
            "id": persona.id,
            "nombre": persona.nombre,
            "edad": persona.edad
        })
