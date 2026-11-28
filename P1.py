import numpy as np
import matplotlib.pyplot as plt
import tifffile
from skimage.transform import resize

imagen = tifffile.imread("cathedral.tif") #cargamos la imagen
imagen = np.array(imagen, dtype = float)

L = 0.299 * imagen[:, :, 0] + 0.587 * imagen[:, :, 1] + 0.114 * imagen[:, :, 2]
L = np.log(1 + L) #agregamos la comprensión logaritmica para imagen HDR que se menciona en el enunciado
L = (L - L.min())/ (L.max() - L.min()) #normalizamos la luminancia para que los valores queden entre 0 y 1
h = np.array([1, 4, 6, 4, 1])/ 16 #filtro B3 spline paraq la starlet

#definimos una función que se encargue de suavizar la imagen con el kernel, hacemos el filtro tal que sea separable
def filtro(imagen, kernel):
    mitad = len(kernel)// 2 #este será el centro el filtro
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

#de la clase 19 sabemos que para armar la pirámide laplaciana debemos suavizar (desenfocar) la imagen con un filtro
#gausseano pequeño y lugo achicarla a la mitad. 
def achicaryrestar(imagen):
    suavizada = filtro(imagen, h)
    siguientenivel = suavizada[::2, ::2] #el siguiente nivel usa la imagen reducida a la mitad de su tamaño 

    ipararestar = resize(siguientenivel, imagen.shape, order=1)
    #tenemos que guardar la diferencia con la imagen desenfocada (la que se tuvo que agrandar para que la resta fuera valida)
    diferencia = imagen - ipararestar
    return siguientenivel, diferencia

def piramide(imagen, niveles, kernel):
    imagen1 = imagen
    detalles = []

    for nivel in range(niveles):
        siguientenivel = achicaryrestar(imagen1)[0]
        diferencia = achicaryrestar(imagen1)[1]
        detalles.insert(0, diferencia) #se guarda el detalle de la más gruesa a la más fina
        imagen1 = siguientenivel
    residual = imagen1

    return detalles, residual

def reconstruir(detalles, residual):
    reconstruida = residual
    for i in range(len(detalles)): #se recorre de la capa más gruesa a la más fina
        capa = detalles[i]
        expandida = resize(reconstruida, capa.shape, order = 1) #agrandamos para poder sumar el detalle
        reconstruida = expandida + capa

    return reconstruida

def starlet(imagen, niveles, h):
    detalles = []
    for nivel in range(niveles):
        paso = 2**nivel
        largo = (len(h)-1) * paso + 1 #nuevo largo del filtro, considerando que se le agregaran ceros ("filtro agujereado")
        nuevofiltro = np.zeros(largo)
        #para starlet ahora en vez de reducir la imagen, tenemos que agrandar el filtro
        for i in range(len(h)):
            nuevofiltro[i*paso] = h[i]

        suavizada = filtro(imagen, nuevofiltro)
        detalle = imagen - suavizada
        detalles.insert(0, detalle) #seguimos guardando los detalles de la capa más gruesa a la más delgada
        imagen = suavizada

    residual = imagen
    reconstruida = residual
    #reconstruimos la imagen con la inversa de la transformada, lo que es simplemente sumar las capas y el residual
    for capa in detalles:
        reconstruida = reconstruida + capa

    return detalles, residual, reconstruida
niveles = 5
detalles, residual = piramide(L, niveles, h)
reconstruida = reconstruir(detalles, residual)

detalles_st, residual_st, reconstruida_st = starlet(L, niveles, h)

RMSE = np.sqrt(np.mean((L - reconstruida)**2))
print("RMSE piramide Laplaciana:", RMSE)

RMSE_st = np.sqrt(np.mean((L - reconstruida_st)**2))
print("RMSE starlet:", RMSE_st)

#__________________________________________
#plt.figure(figsize=(10,5))
#plt.subplot(1,2,1)
#plt.imshow(L, cmap = "gray")
#plt.title("Original")

#plt.subplot(1,2,2)
#plt.imshow(reconstruida, cmap = "gray")
#plt.title("Reconstruida")
#________________________________--
def umbralduro(alpha, capa):
    #definimos el umbral relativo tal como se indica en el enunciado
    umbral = alpha * np.max(np.abs(capa))
    filas = capa.shape[0]
    columnas = capa.shape[1]

    #utilizamos un contador para saber cuantos coeficientes fueron conservados por capa y al final sacar el porcentaje 
    contador = 0
    for fila in range(filas):
        for col in range(columnas):
            #se colocan en 0 los coeficientes que son menores al umbral duro definido por alpha
            if np.abs(capa[fila, col] < umbral):
                capa[fila, col] = 0
            #luego, si este no se colocó en cero se cuenta
            if capa[fila, col] != 0:
                contador += 1

    #finalmente con la cantidad total de coeficientes por capa sacamos el porcentaje
    porcentajecoef = (contador/capa.size) * 100
    return capa, porcentajecoef

a = 0.1
detallesconu = []
for capa in detalles:
    capau, porcentaje = umbralduro(a, capa)
    detallesconu.append(capau)
    print("pirámide (%)", porcentaje)

reconstruidaconu= reconstruir(detallesconu, residual)

detallesconu_st= []
for capa in detalles_st:
    capau, porcentaje = umbralduro(a, capa)
    detallesconu_st.append(capau)
    print("starlet (%)", porcentaje)

reconstruidaconu_st = residual_st + np.sum(detallesconu_st, axis = 0)

#_____descomentar para graficar los 5 niveles de loa pirámide y de la starlet
# plt.figure(figsize=(10, 6))

# for nivel in range(niveles):
#     plt.subplot(2, 3, nivel + 1)
#     plt.imshow(detalles[nivel], cmap="gray")
#     plt.title(f"Piramide nivel {niveles - nivel} {detalles[nivel].shape}")

# plt.subplot(2, 3, 6)
# plt.imshow(residual, cmap="gray")
# plt.title(f"Piramide residual {residual.shape}")

# plt.tight_layout()
# plt.show()

# plt.figure(figsize=(10, 6))

# for nivel in range(niveles):
#     plt.subplot(2, 3, nivel + 1)
#     plt.imshow(detalles_st[nivel], cmap="gray")
#     plt.title(f"Starlet nivel {niveles - nivel} {detalles_st[nivel].shape}")

# plt.subplot(2, 3, 6)
# plt.imshow(residual_st, cmap="gray")
# plt.title(f"Starlet residual {residual_st.shape}")

# plt.tight_layout()
# plt.show()

#__________________descomentar para ver Plots para umbral duro
# plt.figure(figsize=(10, 5))
# plt.subplot(1, 2, 1)
# plt.imshow(L, cmap="gray")
# plt.title("Original")

# plt.subplot(1, 2, 2)
# plt.imshow(reconstruidaconu, cmap="gray")
# plt.title("Reconstrucción pirámide")

# plt.figure(figsize=(10, 5))
# plt.subplot(1, 2, 1)
# plt.imshow(L, cmap="gray")
# plt.title("Original")

# plt.subplot(1, 2, 2)
# plt.imshow(reconstruidaconu_st, cmap="gray")
# plt.title("Reconstrucción starlet")

# plt.show()
#_________________

#Hay que tener en cuenta que las capas están de la más gruesa a la más fina
ganancias = [3, 2, 1, 0.2, 0.3]
#Para esta parte se usa la misma lógica que para el umbral duro, es decir, se recorren las capas y se modifican
def ganancia(arreglo, capas):
    capasmod = []

    for i in range(len(capas)):
        capam = capas[i] * arreglo[i]
        capasmod.append(capam)

    return capasmod

detallesconm = ganancia(ganancias, detalles)
reconstruidaconm = reconstruir(detallesconm, residual)

detallesconm_st = ganancia(ganancias, detalles_st)
reconstruidaconm_st = residual_st + np.sum(detallesconm_st, axis = 0)

plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.imshow(L, cmap="gray")
plt.title("Original")

plt.subplot(1, 2, 2)
plt.imshow(reconstruidaconm, cmap="gray")
plt.title("Reconstrucción pirámide")

plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.imshow(L, cmap="gray")
plt.title("Original")

plt.subplot(1, 2, 2)
plt.imshow(reconstruidaconm_st, cmap="gray")
plt.title("Reconstrucción starlet")

plt.show()