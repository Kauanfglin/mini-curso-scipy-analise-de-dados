import numpy as np
import scipy.linalg

#CRIAR UMA MATRIZ ALEATORIA COM RANDOM

M = np.random.rand(4,4)
print(M)
#CONHECENDO A INVERSAO DA MATRIZ
print (scipy.linalg.inv(M))

print("\n")

#CONHECENDO O DETERMINANTE DA MATRIZ
print(scipy.linalg.det(M))

#CALCULAR O COSS DA MATRIZ

print(scipy.linalg.cosm(M)) 

print("\n")

print(scipy.linalg.sinm(M)) 


print("\n")

print(scipy.linalg.tanm(M))

print("\n")

print(scipy.linalg.logm(M)) #CALCULAR O LOGARITIMO DA MATRIZ

print("\n")

print(scipy.linalg.expm(M)) #CALCULAR O EXPONENCIAL DA MATRIZ

print("\n")

print(scipy.linalg.sqrtm(M)) #CALCULAR A RAIZ QUADRADA DA MATRIZ

print("\n")

print("OUTROS EXEMPLOS")

print("\n")

###Outros exemplos

Array = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(scipy.linalg.det(Array))
print(scipy.linalg.inv(Array))

print("\n")

A = np.array([[1,2,3],[4,5,6],[7,8,9]])
B = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(scipy.linalg.solve(A,B))