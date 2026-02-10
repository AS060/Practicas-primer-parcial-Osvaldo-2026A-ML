# -*- coding: utf-8 -*-
"""
Created on Thu Jan 22 07:34:40 2026

@author: Alfredo
"""
from tkinter import messagebox
import cv2
import easygui as ventana
extension = ["*.jpg","*.phg","*.gif"]
imagen= ventana.fileopenbox(msg="Abrir archivo",
                         title="Buscador de Imagenes", 
                         default="", 
                         filetypes=extension)

#img = cv2.imread("imagen.png")


ext = imagen[len(imagen)-3:]

if ext in ["jpg","png","gif"]:
    print(imagen)
    img = cv2.imread(imagen)
    alto, ancho,_ = img.shape
    print(alto,ancho)
    copia = img.copy()
    copia = cv2.resize(copia, (0,0),fx=0.5,fy=0.5)
    alto2, ancho2,_ =copia.shape
    print(alto2,ancho2)

    cv2.imwrite("copia.jpg", copia)
    #cv2.namedWindow("Imagencopia",cv2.WINDOW_NORMAL)
    cv2.imshow("Imagencopia", copia)
    #cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
    cv2.imshow("Imagen", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Error")
    messagebox.showinfo("Error","Imagen incorrecta")
