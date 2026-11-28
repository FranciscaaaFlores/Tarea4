# Tarea 4
En este repositorio se encuentra un archivo asociado a la pregunta 1 de la Tarea 4 
## Pregunta 1 — Pirámide Laplaciana y transformada starlet (30 puntos)
Para cumplir con el objetivo de esta pregunta, se implementaron varias funciones, entre las que se encuentran:
1) filtro(imagen, kernel), la cual se encarga de suavizar las imagenes para ambas implementaciones (pirámide laplaciana y starlet).
2) achicaryrestar(imagen), se utiliza dentro de la implementación de la pirámide laplaciana por ejemplo, para poder reducir
el tamaño de la imagen a la mitad
3) piramide(imagen, niveles, kernel), esta es una de las funciones principales puesto que calcula las capas de la pirámida laplaciana.
4) reconstruir(detalles, residual), es la función que se encarga de reconstruir la imagen para la implementación de la pirámide laplaciana
5) starlet(imagen, niveles, h), otra de las funciones principales, puesto que en ella se realiza la implementación de la starlet en el cálculo
de niveles y su posterior reconstrucción.
6) umbralduro(alpha, capa), es la encargada de poner en cero los coeficientes de una capa cuando sean menores al umbral definido. Esta función recibe
2 parámetros:
  1. **"alpha"**: Parámetro que determina el umbral duro a partir del cual se hace la reconstrucción.
  2. **"capa"**: Un nivel/capa de cualquier implementación, ya sea pirámide laplaciana o starlet.
8) ganancia(arreglo, capas), es la función que multiplica las capas por un determinado factor, permitiendo enfatizar estructuras. Al igual que umbral duro,
recibe dos parámetros:
  1. **"arreglo"**: Un arreglo que contiene la misma cantidad de elementos como capas tiene la implementación de pirámide laplaciana o starlet. Cada elemento
determina un "peso" o ganancia por el cual se puede amplificar o atenuar cierta capa.
  2. **"capas"**: Lista con las capas de cualquier implementación, ya sea pirámide laplaciana o starlet.

### Cómo usar:
El código no cuenta con interfaz gráfica, sino más bien con sus respectivas líneas en donde se hace cada llamado de función. Además, cabe mencionar
que hay gráficas comentadas para que no aparezcan todas en pantalla al mismo tiempo. 
Con este código es posible, modificar alpha para el umbral duro, modificar el arreglo de ganancias para acentúar o atenuar estructuras de la imagen. 
Si se quieren observar las diferentes capas, además de la imagen residual de ambas implementaciones se pueden descomentar las siguientes líneas:

```python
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
```
Por otro lado, si se quiere hacer uso de la función umbral duro, es necesario descomentar las siguientes líneas para la visualizaciónL:
```python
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
```
En el caso de querer utilizar la función ganancia, esta ya se encuentra descomentada, por lo que basta con modificar el arreglo.

### Resultados:
La salida del código dependiendo de lo que se descomenta son diferentes ventanas con la imagen original y su reconstrucción. Si se descomenta
para visualizar los 5 niveles de cada implementación, la salida son 2 ventanas con 6 imagenes (los 5 niveles más el residual). Si se descomenta la 
función umbral duro, el resultado son 2 ventanas, cada una de 2 imágenes, con la imagen original y su reconstruida con el alpha ingresado. Si se utiliza
la función ganancia, su salida son 2 ventanas, cada una de 2 imágenes, con la imagen original y la reconstruida con las modificaciones ingresadas
en el arreglo.
Además, al correr el código es posible observar en el terminal los RMSE calculados a partir de la imagen original con la reconstruida para ambas implementaciones. Además, 
se imprimen los porcentajes de coeficientes conservados por capa de la función umbral duro. 
