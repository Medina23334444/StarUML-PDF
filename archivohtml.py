#-*- coding: utf-8 -*-

from django.db import models

from Documento import Documento

class ArchivoHTML(Documento):
    class Meta:
        pass

    nombreArchivo = models.CharField()
    etiquetas_semanticas = models.TextField()
    nivel_accesibilidad = models.TextField()
    estado = models.CharField()
    cantidad_etiquetas = models.IntegerField()
    lenguaje_HTML = models.TextField()


    def analizarEstructuraSemantica(self, ):
        pass

    def exportarHTML(self, ):
        pass

