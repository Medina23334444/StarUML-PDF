#-*- coding: utf-8 -*-

from django.db import models

class ReporteConversion(models.Model):
    class Meta:
        pass

    fecha_generacion = models.DateField()
    resumen_errores = models.TextField()
    resumen_advertencias = models.TextField()


    def generarReporte(self, ):
        pass

    def exportarReporte(self, ):
        pass

