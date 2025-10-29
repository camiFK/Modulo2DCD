import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data.csv')

# Ejercicio 1

tipos_cultivo = df['cultivo'].unique()

print(f"En la Provincia de Buenos Aires hay {tipos_cultivo.__len__()} tipos de cultivos diferentes. Los cultivos son: {', '.join(tipos_cultivo)}")

# Ejercicio 2 

ajo = df[df['cultivo'].str.lower() == 'ajo']

municipio_principal = (ajo.groupby('municipio_nombre')['superficie_sembrada']
    .sum()
    .idxmax())

print("El principal Municipio productor de Ajo en la Provincia es:", municipio_principal)

anio_max_superficie = (ajo.groupby('año')['superficie_sembrada']
    .sum()
    .idxmax())

print("El año con mayor superficie sembrada de Ajo fue:", anio_max_superficie)

anio_max_rend = (ajo.groupby('año')['rendimiento']
    .mean()
    .idxmax())

print("El año con mayor rendimiento medio de Ajo fue:", anio_max_rend)

# Ejercicio 3

baradero_2023 = df[(df['municipio_nombre'].str.lower() == 'baradero') & (df['año'] == 2023)]

mayor_cultivo = baradero_2023.loc[baradero_2023['produccion'].idxmax(), 'cultivo']
print("El cultivo que mas produjo Baradero en 2023 es:", mayor_cultivo)

# Gráfico de barras
baradero_2023.plot(kind='bar', x='cultivo', y='produccion', legend=False)
plt.title("Producción en Baradero 2023")
plt.ylabel("Toneladas")
plt.show()


# Ejercicio 4

produccion_anual = df.groupby(['cultivo', 'año'])['produccion'].sum().reset_index()

resultados = produccion_anual.loc[produccion_anual.groupby('cultivo')['produccion'].idxmax()]
print("Resultados del análisis:", resultados)

plt.figure(figsize=(10,6))
for cultivo in df['cultivo'].unique():
    subset = produccion_anual[produccion_anual['cultivo'] == cultivo]
    plt.plot(subset['año'], subset['produccion'], label=cultivo)

plt.legend()
plt.title("Mejores años de producción por cultivo")
plt.xlabel("Año")
plt.ylabel("Toneladas")
plt.show()
