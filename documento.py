#-*- coding: utf-8 -*-

from django.db import models

class Documento(models.Model):
    class Meta:
        pass

    nombre_archivo = models.CharField()
    ruta_archivo = models.CharField()
    tamaño = models.FloatField()
    estado = models.CharField()
    version = models.CharField()
    numero_paginas = models.IntegerField()


