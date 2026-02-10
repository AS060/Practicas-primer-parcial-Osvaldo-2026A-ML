# -*- coding: utf-8 -*-
"""
Created on Thu Jan 29 07:28:40 2026

@author: Alfredo
"""

"""
import cv2
img = cv2.imread("Imagen.png")

cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
cv2.imshow("Imagen", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
"""

import cv2
img = cv2.imread("Imagen.png")
roi = cv2.selectROI("ROI", img)
nuevaImagen = img[int(roi[1]):int(roi[1]+roi[3]),int(roi[0]):
                  int(roi[0]+roi[2])]
alto, ancho,_ = nuevaImagen.shape
nuevaImagen = cv2.resize(nuevaImagen,(ancho,alto))
cv2.imwrite("recorte.jpg", nuevaImagen)
recorte = cv2.imread("recorte.jpg")
cv2.imshow("recote", recorte)
R,G,B = cv2.split(recorte)

while(True):
    if cv2.waitKey(1) & 0xFF == ord ('a'):
        print("presionaste la letra A")
        cv2.imshow("R", R) 
    if cv2.waitKey(1) & 0xFF == ord ('s'):
        print("presionaste la letra S")
        cv2.imshow("G", G)  
    if cv2.waitKey(1) & 0xFF == ord ('d'):
        print("presionaste la letra D")
        cv2.imshow("B", B)    
    if cv2.waitKey(1) & 0xFF == ord ('q'):
        print("salir")
        break
    
    

#cv2.namedWindow("recorte",cv2.WINDOW_NORMAL)


#cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
cv2.imshow("Imagen", img)
cv2.waitKey(0)
cv2.destroyAllWindows()