import numpy as np
# Creamos un array de 5x4
a = np.array([
    [0,1,1,0,1],
    [1,0,0,0,1],
    [1,1,1,1,0],
    [0,1,0,1,0]])
# Extraemos el subarray de 2x3 de la esquina superior izquierda
s1 = a[:2,:3]
# Extraemos el subarray de 2x3 de la esquina inferior derecha
s2 = a[2:,2:]
# Los sumamos
s = s1 + s2
# Suamos todos los elementos de s
print(s.sum())

# El error estaba en el primer slicing, que debía ser a[:2,:3] en lugar de [1,:3]