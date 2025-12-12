#-*- coding: utf-8 -*-

from django.db import models

from Documento import Documento

class DocumentoPDF(Documento):
    class Meta:
        pass

    nombreArchivo = models.CharField()
    rutaArchivo = models.CharField()
    tipo_contenido = models.CharField()
    tamaño = models.CharField()
    estado = models.CharField()
    versionPDF = models.CharField()
    tiene_etiquetas = models.BooleanField()


    def obtenerContenido(self, ):
        pass

    def analizarEstructuraInicial(self, ):
        pass

    def validarFormato(self, ):
        pass

    def obtenerMetadatos(self, ):
        pass

