import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

pasos = 80000
caminatas = 5

pasosRandom = np.random.choice([-1, 1], size=(caminatas, pasos))

# sumatoria del eje
todasLasCaminatas = pasosRandom.cumsum(axis=1)

# print("[Debug] Todas las caminatas:", todasLasCaminatas)

# Gráfico con subplots
figura = plt.figure(figsize=(12, 10)) 

gs = figura.add_gridspec(2, 2, height_ratios=[1.5, 1])

ax1 = figura.add_subplot(gs[0, :]) 

for i in range(caminatas):
    ax1.plot(todasLasCaminatas[i])
ax1.set_title("5 caminatas al azar", pad=20, size=12)
ax1.grid(True, linestyle='--', alpha=0.7)  
ax1.set_ylabel('Posición')
ax1.xaxis.set_visible(False)

# resultados
masSubio = np.argmax(todasLasCaminatas[:, -1])  
masBajo = np.argmin(todasLasCaminatas[:, -1])  

# primer subplot (positivo)
ax2 = figura.add_subplot(gs[1, 0])
ax2.plot(todasLasCaminatas[masSubio], 'g-', linewidth=2)
ax2.set_title("Mas se alejó +", pad=10, size=10)
ax2.grid(True, linestyle='--', alpha=0.7)
ax2.xaxis.set_visible(False)

# segundo subplot (negativo)
ax3 = figura.add_subplot(gs[1, 1])
ax3.plot(todasLasCaminatas[masBajo], 'r-', linewidth=2)
ax3.set_title("Mas se alejó -", pad=10, size=10)
ax3.grid(True, linestyle='--', alpha=0.7)
ax3.set_xlabel('Pasos')
ax3.xaxis.set_visible(False)

plt.tight_layout()
plt.show()
