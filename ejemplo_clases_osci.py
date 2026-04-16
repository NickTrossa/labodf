# -*- coding: utf-8 -*-
#!/usr/bin/python
import numpy as np
import matplotlib.pyplot as plt
import scipy.misc
import os
import scipy.optimize as opt
import scipy.stats as stats
from instrumentos import Osciloscopio

#usa las clases definidas en instrumentos.py
#Ingresa el path para guardar los datos

def adquirirDatos(path):
    os.chdir(path)
    #Ingresa tipo de distribución al comparar. Pueden ser ambas

    #Parámetros de los experimentos
    escalaT = 100E-6 #Tiempo de medición. Tiempo en qué integra el osciloscopio. Considerar coherencia
    escalaV = 10E-3 #Escala de tensión. 
    #thres = -5e-3 #Tensiones mayores a este valor (del PMT se observa tensiones negativas) es **ruido**
    N = 10 #Número de experimentos

    osci = Osciloscopio('USB0::0x0699::0x0363::C065087::INSTR')
    open("eventos.csv","w").close()
    open("cuentas.csv","w").close()
    #cuentas = []
    for i in range(N):
        #eventos = []
        osci.setTiempo(escala = escalaT, cero = 0) #No afecta la medición cambiar el cero del tiempo
        osci.setCanal(canal = 1, escala = escalaV, cero = 0)		
    #print(osci.getCanal(canal = 1))    
        tiempo, data = osci.getVentana(1); #Mide en el canal 1
    
        np.savetxt("medicion_{0}.csv".format(i), 
                   np.vstack((tiempo,data)).T, delimiter=',') #Guarda los datos crudos, separados por ,
    

 