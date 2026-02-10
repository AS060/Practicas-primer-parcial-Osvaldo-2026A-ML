# -*- coding: utf-8 -*-
"""
Created on Thu Jan 22 09:37:13 2026

@author: Alfredo
"""

import cv2

img = cv2.imread("imagen.png")
copia = img.copy()
img2 = cv2.cvtColor(copia, cv2.COLOR_BGR2HSV)
H,S,V = cv2.split(img2)

R,G,B = cv2.split(img)


cv2.namedWindow("R",cv2.WINDOW_NORMAL)
cv2.imshow("R", R)
cv2.imwrite("R.jpg", R)
cv2.namedWindow("G",cv2.WINDOW_NORMAL)
cv2.imshow("G", G)
cv2.imwrite("G.jpg", G)
cv2.namedWindow("B",cv2.WINDOW_NORMAL)
cv2.imshow("B", B)
cv2.imwrite("B.jpg", B)
cv2.namedWindow("H",cv2.WINDOW_NORMAL)
cv2.imshow("H", H)
cv2.imwrite("H.jpg", H)
cv2.namedWindow("S",cv2.WINDOW_NORMAL)
cv2.imshow("S", S)
cv2.imwrite("S.jpg", S)
cv2.namedWindow("V",cv2.WINDOW_NORMAL)
cv2.imshow("V", V)
cv2.imwrite("V.jpg", V)
cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
cv2.imshow("Imagen", img)
cv2.waitKey(0)
cv2.destroyAllWindows()