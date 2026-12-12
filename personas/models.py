from django.core.validators import RegexValidator
from django.db import models

# Create your models here.
class Domicilio(models.Model):
    calle =models.CharField(max_length=100)
    no_calle = models.IntegerField()
    pais = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.calle} {self.no_calle} {self.pais}'


class Persona(models.Model):
    cedula = models.CharField( max_length=10, unique=True, null=True, blank=True,verbose_name='N.º IDENTIFICACIÓN',
                               validators=[RegexValidator(r'^\d{10}$', 'Debe tener exactamente 10 números')])
    nombre = models.CharField(max_length=100, verbose_name='NOMBRE')
    apellido = models.CharField(max_length=100, verbose_name='APELLIDO')
    edad = models.IntegerField(verbose_name='EDAD')
    telefono = models.CharField(max_length=10,null=True,blank=True,verbose_name='TELÉFONO',
        validators=[RegexValidator(r'^\d{10}$', 'Debe tener exactamente 10 números')])
    email = models.EmailField(verbose_name='EMAIL')
    domicilio = models.ForeignKey(Domicilio, on_delete=models.CASCADE, verbose_name='DOMICILIO')



    def __str__(self):
        return f'{self.nombre} {self.apellido} {self.edad} {self.email}'



def save(self, *args, **kwargs):
    self.nombre = self.nombre.upper()
    self.apellido = self.apellido.upper()
    if self.email:
        self.email = self.email.upper()
    super().save(*args, **kwargs)