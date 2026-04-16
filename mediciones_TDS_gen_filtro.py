# -*- coding: utf-8 -*-
"""
Created on Fri Dec 13 11:51:54 2019

@author: Adriana
"""
#%%

import time
import pandas as pd
import pyvisa as visa
import numpy as np


#import os.path
#from importlib import reload



#%%-----------------------------Inicializar osciloscopio------------------------------------------ 

# Este string determina el intrumento que van a usar.
# Lo tienen que cambiar de acuerdo a lo que tengan conectado (installar NI VISA y 
#TEK VISA).
rm = visa.ResourceManager()

instrumentos = rm.list_resources()  
print(instrumentos)
resource_name = instrumentos[0]

#inicializamos la comunicacion

osci = rm.open_resource(resource_name)



print('Datos del osciloscopio:', osci.query('*IDN?'))



# Modo de transmision: Binario
resource_name2 = instrumentos[1]


# Abre la sesion VISA de comunicacion
fungen = rm.open_resource(resource_name2)

print('Datos del gnerador:',fungen.query('*IDN?'))

#%% ---------------------------- Funciones -------------------------------------------------------

#pide la configuración del osciloscopio
    
xze,xin=osci.query_ascii_values('WFMPRE:XZE?;XIN?',separator=';') #conf. base de tiempo
yze1,ymu1,yoff1=osci.query_ascii_values('WFMPRE:CH1:YZE?;YMU?;YOFF?',separator=';') #conf. vertical canal 1
yze2,ymu2,yoff2=osci.query_ascii_values('WFMPRE:CH2:YZE?;YMU?;YOFF?',separator=';') #conf. vertical canal 2

## Modo de transmision: Binario (osea, la onda digitalizada)
osci.write('DAT:ENC RPB') 
osci.write('DAT:WID 1') 

 





#%% ---------------------------------Mediciones---------------------------------------

#medicion en multiples canales


nombre = 'pruebaf' #nombre raiz del archivo donde se guardaran los datos

#cant_med = 4
# tiempo = float(input("Introduzca el tiempo a medir: "))
frec = float(input("Introduzca la frecuencia de muestreo en Hz: "))#fija el tiempo entre mediciones
frec1 = float(input("Introduzca la frecuencia minima en Hz: "))
frec2 = float(input("Introduzca la frecuencia maxima en Hz: "))
#paso = float(input("Introduzca el paso en Hz: "))
N=int(input("Introduzca el número de mediciones: "))


#iniciar_desde = 1 #desde donde comienza la numeracion de los archivos 

espera = 1 # Tiempo de espera entre mediciones en segundos.        

k=1
frecuencias = np.linspace(frec1, frec2, N) #espcaido lineal
#frecuencias = np.geomspace(frec1, frec2, N) #espcaido logaritmico
frecmed=[]
for freq in frecuencias:
    fungen.write('FREQ %f' % freq)
    time.sleep(1/frec)
    print('Medicion ' + str(int(k)))
    num_str = int(k )
    
    #leo las curvas como datos binarios
    osci.write('DAT:SOU CH1' )
    data1=osci.query_binary_values('CURV?', datatype='B',container=np.array)
    osci.write('DAT:SOU CH2')    
    data2=osci.query_binary_values('CURV?', datatype='B',container=np.array)

    #transformo los datos 
    tiempo = xze + np.arange(len(data1)) * xin #tiempos en s
    data1V=(data1-yoff1)*ymu1+yze1 #tensión canal 1 en V
    data2V=(data2-yoff2)*ymu2+yze2 #tensión canal 2 en V 
    mediciones=np.zeros([3,2500])
    mediciones=[tiempo,data1V,data2V]
    mediciones=np.transpose(mediciones)
    datos=pd.DataFrame(mediciones)
    filename = nombre+str(freq)+' {}.csv'.format(num_str)
    datos.to_csv(filename)
    k=k+1
        
print('Fin de las mediciones. Cerrando comunicacion con el osciloscopio...')

osci.close()
fungen.close()

print('Comunicacion con el osciloscpio y generador  terminada.')









