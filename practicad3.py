# -*- coding: utf-8 -*-
"""
Created on Fri Jan 23 10:24:30 2026

@author: Alfredo
"""

import cv2
img = cv2.imread("imagen.png")
copiagris= img.copy()
copiagris=cv2.cvtColor(copiagris, cv2.COLOR_BGR2GRAY)
cv2.imwrite("Gris.jpg", copiagris)
copiagris = cv2.imread("Gris.jpg")
#cv2.namedWindow("Gris",cv2.WINDOW_NORMAL)
#cv2.imshow("Gris", copiagris)
#concatenamos las matrices Vertical y Horisontal
dosimagenes = cv2.hconcat([img,copiagris])

cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
cv2.imshow("Imagen", dosimagenes)
cv2.waitKey(0)
cv2.destroyAllWindows()