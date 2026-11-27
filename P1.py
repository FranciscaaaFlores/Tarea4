import numpy as np
import matplotlib.pyplot as plt

imagen = plt.imread("cathedral.tif") #cargamos la imagen
imagen = np.array(imagen, dtype = float)

if imagen.ndim == 3: #si la imagen es RGB
    L = 0.299 * imagen[:, :, 0] + 0.587 * imagen[:, :, 1] + 0.114 * imagen[:, :, 2]
else:
    L = imagen

L = (L - L.min())/ (L.max() - L.min()) #normalizamos la luminancia para que los valores queden entre 0 y 1
h = np.array([1, 4, 6, 4, 1])/ 16 #filtro B3 spline paraq la starlet
mitad = len(h)// 2 #este será el centro el filtro

