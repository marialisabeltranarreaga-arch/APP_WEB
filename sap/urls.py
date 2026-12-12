"""
URL configuration for sap project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from personas.views import (nuevaPersona, DATOSPersona, editarPersona, eliminarPersona,
                            domicilios, datosDomicilio, nuevoDomicilio, editarDomicilio, eliminarDomicilio)
from webapp.views import ACCESO

urlpatterns = [
    path('ADMIN/', admin.site.urls),
    path('', ACCESO, name='INICIO'),
    path('DATOS/<int:id>/', DATOSPersona, name='DATOS'),
    path('NUEVA/', nuevaPersona, name='NUEVA'),
    path('EDITAR/<int:id>/', editarPersona, name='EDITAR'),
    path('ELIMINAR/<int:id>/', eliminarPersona, name='ELIMINAR'),
    path('DOMICILIOS/', domicilios, name='DOMICILIOS'),
    path('DOMICILIOS/DATOS/<int:id>/', datosDomicilio, name='DATOS_DOMICILIO'),
    path('DOMICILIOS/NUEVO/', nuevoDomicilio, name='NUEVO_DOMICILIO'),
    path('DOMICILIOS/EDITAR/<int:id>/', editarDomicilio, name='EDITAR_DOMICILIO'),
    path('DOMICILIOS/ELIMINAR/<int:id>/', eliminarDomicilio, name='ELIMINAR_DOMICILIO'),



]
