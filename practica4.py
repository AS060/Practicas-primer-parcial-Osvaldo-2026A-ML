# -*- coding: utf-8 -*-
"""
Created on Fri Jan 23 10:42:58 2026

@author: Alfredo
"""

import cv2
img = cv2.imread("Imagen.png")
ancho, alto,_ = img.shape
parte1 = img[0:210,0:749]
parte2 = img[211:419,0:749]


mitad1 = cv2.resize(parte1,(alto,ancho))
mitad2 = cv2.resize(parte2,(alto,ancho))

cv2.imwrite("mita1.jpg",mitad1)
mitad1 = cv2.imread("mita1.jpg")
#cv2.namedWindow("Parte1",cv2.WINDOW_NORMAL)
#cv2.imshow("Parte1", parte1)

cv2.imwrite("mita2.jpg",mitad2)
mitad2 = cv2.imread("mita2.jpg")
#cv2.namedWindow("Parte2",cv2.WINDOW_NORMAL)
#cv2.imshow("Parte2", parte2)


dosimagenes = cv2.vconcat([img,mitad2,mitad1])

cv2.imshow("Imagen", dosimagenes)
cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
cv2.waitKey(0)
cv2.destroyAllWindows()