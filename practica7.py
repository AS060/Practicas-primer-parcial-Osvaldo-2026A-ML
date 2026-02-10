# -*- coding: utf-8 -*-
"""
Created on Thu Jan 29 09:09:04 2026

@author: Alfredo
"""

"""
rangos de colores
Verde
verde claro: 25, 20, 20
verde oscuro: 100, 255, 255
Azul
Azul claro: 100,100,20
Azul oscuro: 125,255,255
Rojo
rojo claro1: 0,100,20
rojo oscuro1: 5,255,255
rojo claro2: 175,100,20
rojo oscuro2:179,255,255
amarillo
amarillo claro: 15 100 20
amarillo oscuro: 45 255 255
blanco
blanco claro: 220 220 220
blanco oscuro: 255 255 255
"""

import numpy as np
import cv2
img = cv2.imread("frente.png")
cv2.putText(img, "colores a cambiar", #texto
            (220,50), #coordenadas x(ancho) , y (alto)
            cv2.FONT_HERSHEY_SIMPLEX, #tipo de letra
            1, #tamaño
            (0,0,255), #color en rgb
            2) #grosor

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
verde1 = np.array([25, 20, 20])
verde2 = np.array([100, 255, 255])
kernel = np.ones((7,7),np.uint8)
mascara = cv2.inRange(hsv, verde1, verde2)
mascara = cv2.morphologyEx(mascara, cv2.MORPH_CLOSE, kernel)
mascara = cv2.morphologyEx(mascara, cv2.MORPH_OPEN, kernel)
resultado = cv2.bitwise_and(img, img, mask=mascara)
contorno,_= cv2.findContours(mascara, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)


for i in contorno:
    area = cv2.contourArea(i)
    if area > 500:
        cv2.drawContours(resultado, [i], -1, (179,255,255),3)
        print(area)
        x,y,w,h = cv2.boundingRect(i)
        areas = f"Area: {int(area)}"
        cv2.putText(resultado, areas, (x+100,y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,0,0), 2)

cv2.imshow("Mascara", mascara)
cv2.imshow("Resultado", resultado)
cv2.imshow("HSV",hsv)

cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
cv2.imshow("Imagen", img)
cv2.waitKey(0)
cv2.destroyAllWindows()