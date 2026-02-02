import numpy as np
import scipy.integrate as integrate

Res,Error = integrate.quad(lambda x: x**2, 0, 2)
# o quad serve para integrar uma funcao
print(Res)
print(Error)

#Integral double
print("\n")
print(integrate.dblquad(lambda x,y : x**2 + y**2, 0, 2, lambda x : 0, lambda x : 2)) #integral duplas

#Integral triple
print("\n")
print(integrate.tplquad(lambda x,y,z : x**2 + y**2 + z**2, 0, 2, lambda x : 0, lambda x : 2, lambda x,y : 0, lambda x,y : 2))

#Integral numerica
print("\n")
print(integrate.nquad(lambda x,y : x**2 + y**2, [[0,2],[0,2]]))

#Integral complexa
print("\n")
print(integrate.quad(lambda x: np.sin(x), 0, np.pi/2))