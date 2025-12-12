#-*- coding: utf-8 -*-

from django.db import models

from Documento import Documento

class ArchivoEPUB(Documento):
    class Meta:
        pass

    nombreArchivo = models.CharField()
    metadatos_accesibilidad = models.TextField()
    versionEPUB = models.CharField()
    estado = models.CharField()
    esquema_validacion = models.TextField()
    incluye_navegacion = models.BooleanField()
    recursos_incluidos = models.TextField()


    def generarManifest(self, ):
        pass

    def empaquetarContenido(self, ):
        pass

    def exportarEPUB(self, ):
        pass

