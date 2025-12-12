#-*- coding: utf-8 -*-

from django.db import models

class ConversorFormato(models.Model):
    class Meta:
        pass

    formato_destino = models.TextField()
    fecha_conversion = models.DateField()
    tiempo_ejecucion = models.FloatField()


    def convertirPDFaHTML(self, ):
        pass

    def convertirPDFaEPUB(self, ):
        pass

