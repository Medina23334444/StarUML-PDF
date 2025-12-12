#!/usr/bin/python
#-*- coding: utf-8 -*-

from enum import Enum

class EstadoDocumento(Enum):
    PENDIENTE = 1
    VALIDADO = 2
    CONVERTIDO = 3
    NO_CONVERTIDO = 4
    EN_PROCESO = 5
