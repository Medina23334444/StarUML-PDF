#-*- coding: utf-8 -*-

from django.db import models

class ValidadorAccesibilidad(models.Model):
    class Meta:
        pass

    herramienta = models.CharField()
    resultado = models.TextField()
    fecha_validacion = models.DateField()


    def validarArchivo(self, ):
        pass

