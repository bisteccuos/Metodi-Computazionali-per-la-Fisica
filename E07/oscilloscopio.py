import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('oscilloscope.csv')

time = df['time'].values
signal1 = df['signal1'].values
signal2 = df['signal2'].values

plt.figure(figsize=(10, 5))
plt.plot(time, signal1, label='Segnale 1', color='royalblue', alpha=0.8)
plt.plot(time, signal2, label='Segnale 2', color='orange', alpha=0.8)
plt.xlabel('Tempo')
plt.ylabel('Ampiezza')
plt.title('Segnali dell\'oscilloscopio')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()

# Calcolo derivata con differenza centrale
def derivata_centrale(x,y,p):
    # mi calcola la derivata numerica usando un passo p per la differenza centrale
    # separo intervalli
    derivata = (x[2*p:]-x[:-2*p]) / (2*p)
    t_derivati = time[p:-p]
    return t_derivati, derivata

valori_h = [1, 5, 20]

#grafico
plt.figure(figsize=(10, 6))
for h in valori_h:
    t_der, der1 = derivata_centrale(signal1, h)
    plt.plot(t_der, der1, label=f'Derivata (h={h})', alpha=0.7)
    plt.xlabel('Tempo')

h_ottimale = 5
t_der, der1 = derivata_centrale(signal1, h_ottimale)
_, der2 = derivata_centrale(signal2, h_ottimale)

plt.figure(figsize=(10, 5))
plt.plot(t_der, der1, label='Derivata Segnale 1 (h=5)', color='crimson')
plt.plot(t_der, der2, label='Derivata Segnale 2 (h=5)', color='darkcyan')
plt.xlabel('Tempo')
plt.ylabel('Derivata')
plt.title('Derivate calcolate con differenza centrale')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()