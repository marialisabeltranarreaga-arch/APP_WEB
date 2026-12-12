from django.forms.models import modelform_factory
from django.shortcuts import render, redirect, get_object_or_404

from personas.models import Persona, Domicilio
# Create your views here.

def DATOSPersona(request,id):
   persona = Persona.objects.get(pk=id)
   return render(request,'personas/DATOS.html', {'uni_persona': persona})
   # CONTEXT = {'UNI_PERSONA': PERSONA}
   # RETURN RENDER (REQUEST, 'PERSONA/DETALLE-HTML', CONTEXT)

PersonaForm = modelform_factory(Persona, exclude=())
#PersonaForm = modelform_factory(Persona, exclude=('domicilio','email'))

DomicilioForm = modelform_factory(Domicilio, exclude=())

def nuevoDomicilio(request):
    if request.method == 'POST':
        formaDomicilio = DomicilioForm(request.POST)
        if formaDomicilio.is_valid():
            formaDomicilio.save()
            return redirect('DOMICILIOS')
    else:
        formaDomicilio = DomicilioForm()
    return render(request, 'personas/NUEVO_DOMICILIO.html', {'formaDomicilio': formaDomicilio})

def domicilios(request):
    lista = Domicilio.objects.all().order_by('id')
    return render(request, 'personas/DOMICILIOS.html',
                  {'lista_domicilios': lista, 'conteo_domicilios': lista.count()})


def datosDomicilio(request, id):
    domicilio = get_object_or_404(Domicilio, pk=id)
    return render(request, 'personas/DATOS_DOMICILIO.html', {'uni_domicilio': domicilio})


def editarDomicilio(request, id):
    domicilio = get_object_or_404(Domicilio, pk=id)
    if request.method == 'POST':
        forma = DomicilioForm(request.POST, instance=domicilio)
        if forma.is_valid():
            forma.save()
            return redirect('DOMICILIOS')
    else:
        forma = DomicilioForm(instance=domicilio)
    return render(request, 'personas/EDITAR_DOMICILIO.html', {'formaDomicilio': forma})


def eliminarDomicilio(request, id):
    domicilio = get_object_or_404(Domicilio, pk=id)
    domicilio.delete()
    return redirect('DOMICILIOS')

def nuevaPersona(request):
    if request.method == 'POST':  # 2DA FASE
        formaPersona = PersonaForm(request.POST)
        if formaPersona.is_valid():
            formaPersona.save()
            return redirect('INICIO')

        else: #LLENO FORM CON ERRORES
            return render(request, 'personas/NUEVO.html', {'formaPersona': formaPersona})

    else: # 1ERA FASE
        formaPersona = PersonaForm()
        return render(request, 'personas/NUEVO.html', {'formaPersona': formaPersona})



def editarPersona(request,id):
    if request.method == 'POST':
        persona = Persona.objects.get(pk=id)
        formaPersona = PersonaForm(request.POST, instance=persona)
        if formaPersona.is_valid():
            formaPersona.save()
            return redirect('INICIO')

        else:
            return render(request, 'personas/EDITAR.html', {'formaPersona': formaPersona})

    else:
        persona = Persona.objects.get(pk=id)
        formaPersona = PersonaForm(instance=persona)
        return render(request, 'personas/EDITAR.html', {'formaPersona': formaPersona})



def eliminarPersona(request, id):
        persona = Persona.objects.get(pk=id)
        persona.delete()
        return redirect('INICIO')















