import numpy as np
import matplotlib.pyplot as plt
import tifffile

imagen = tifffile.imread("cathedral.tif") #cargamos la imagen
imagen = np.array(imagen, dtype = float)

if imagen.ndim == 3: #si la imagen es RGB
    L = 0.299 * imagen[:, :, 0] + 0.587 * imagen[:, :, 1] + 0.114 * imagen[:, :, 2]
else:
    L = imagen

L = (L - L.min())/ (L.max() - L.min()) #normalizamos la luminancia para que los valores queden entre 0 y 1
h = np.array([1, 4, 6, 4, 1])/ 16 #filtro B3 spline paraq la starlet
mitad = len(h)// 2 #este será el centro el filtro

#definimos una función que se encargue de suavizar la imagen con el kernel, hacemos el filtro tal que sea separable
def filtro(imagen, kernel):
    #primero lo aplicamos a las filas
    filas = np.zeros(imagen.shape)
    for i in range(imagen.shape[0]):
        padding = np.pad(imagen[i, :], mitad, mode = "reflect") # realizamos mirror padding
        filas[i,:] = np.convolve(padding, kernel, mode = "valid") #calculamos la convolución y guardamos la fila

    #ahora tomamos lo anterior y suavizamos por columnas
    completo = np.zeros(imagen.shape)
    for i in range(imagen.shape[1]):
        padding = np.pad(filas[ :,i], mitad, mode = "reflect") 
        completo[:, i] = np.convolve(padding, kernel, mode = "valid") 

    return completo

suavizada = filtro(L, h)
print(L.shape)
print(suavizada.shape)

plt.figure(figsize=(10,5))
plt.subplot(1,2,1)
plt.imshow(L, cmap = "gray")
plt.title("Original")

plt.subplot(1,2,2)
plt.imshow(suavizada, cmap = "gray")
plt.title("Suavizada")

plt.show()