from django.shortcuts import render

# Create your views here.
from personas.models import Persona, Domicilio

def ACCESO(request):
    no_personas = Persona.objects.count()
    no_domicilios = Domicilio.objects.count()
    personas = Persona.objects.all().order_by('id')
    domicilios = Domicilio.objects.all().order_by('id')

    context = {
        'conteo_personas': no_personas,
        'lista_personas': personas,
        'no_domicilios': no_domicilios,
        'domicilios': domicilios,
    }
    return render(request, 'ACCESO.html', context)