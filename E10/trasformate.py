import numpy as np
import pandas as pd
from scipy import constants, fft
import matplotlib.pyplot as plt

'''
Diversi tipi di rumore sono identificati da come
l'ampiezza delle oscillazioni e' legata alla loro
frequenz, tale relazione si rispecchia in uno spettro
di potenza di pendenza diversa.
- Il rumore bianco ha la stessa ampiezza su tutte le frequenze;
- Il rumore rosa ha un'ampiezza che dipende dal reciproco della frequenza;
- Il rumore rosso (anche detto rumore marrone) è legato al moto browniano e dipende dal reciproco della frequenza quadrata.
In generale la dipendenza dello spettro di potenza dalla frequenza può essere espressa come 1/f^α, dove α è un esponente che caratterizza il tipo di rumore:
- α = 0: rumore bianco
- α = 1: rumore rosa
- α = 2: rumore rosso
'''

'''
Realizzare uno script python che:
- Legga i tre file messi a disposizione;
- Produca un grafico dei tre segnali di ingresso;
- Calcoli la trasformata di Fourier dei segnali di ingreso e produca il grafico dello spettro di potenza;
- Faccia il fit dei tre spettri di potenza per determinarne l'andamento in funzione della frequenza e identifichi il tipo di rumore per ogni serie di dati sulla base dell'esponente ottenuto;
- Confronti i tre spettri di potenza e i relativi fit.
- Interpretare i risultati conforntando i tre spettri di potenza assieme ai segnali.
'''
# Lettura dei dati
data1 = pd.read_csv("data_sample1.csv")
data2 = pd.read_csv("data_sample2.csv")
data3 = pd.read_csv("data_sample3.csv")

t1 = data1["time"].values
x1 = data1["meas"].values

t2 = data2["time"].values
x2 = data2["meas"].values

t3 = data3["time"].values
x3 = data3["meas"].values

#Grafico dei segnali in ingresso
plt.figure(figsize=(12, 8))

plt.subplot(3, 1, 1)
plt.plot(t1, x1, color='blue')
plt.title('Segnale 1')
plt.xlabel('Tempo [s]')
plt.ylabel('Ampiezza')

plt.subplot(3, 1, 2)
plt.plot(t2, x2, color='orange')
plt.title('Segnale 2')
plt.xlabel('Tempo [s]')
plt.ylabel('Ampiezza')

plt.subplot(3, 1, 3)
plt.plot(t3, x3, color='green')
plt.title('Segnale 3')
plt.xlabel('Tempo [s]')
plt.ylabel('Ampiezza')
plt.tight_layout()

plt.show()

dt = np.mean(np.diff(t1))  #Con sampling uniforme
N1 = len(x1)
N2 = len(x2)
N3 = len(x3)

x1_fft = fft.fft(x1)
x2_fft = fft.fft(x2)
x3_fft = fft.fft(x3)

#tolgo media per evitare i picchi a frequenza zerp
x1_centrata = x1 - np.mean(x1)
x2_centrata = x2 - np.mean(x2)
x3_centrata = x3 - np.mean(x3)

fft1 = fft.fft(x1_centrata)
fft2 = fft.fft(x2_centrata)
fft3 = fft.fft(x3_centrata)

freq1 = fft.fftfreq(N1, dt)
freq2 = fft.fftfreq(N2, dt)
freq3 = fft.fftfreq(N3, dt)

spettro1 = (np.abs(fft1) ** 2) / N1
spettro2 = (np.abs(fft2) ** 2) / N2
spettro3 = (np.abs(fft3) ** 2) / N3

mask1 = freq1 > 0
mask2 = freq2 > 0
mask3 = freq3 > 0

f1 = freq1[mask1]
f2 = freq2[mask2]
f3 = freq3[mask3]

p1 = spettro1[mask1]
p2 = spettro2[mask2]
p3 = spettro3[mask3]

plt.figure(figsize=(12, 8))
plt.subplot(3, 1, 1)
plt.loglog(f1, p1, color='blue')
plt.title('Spettro di potenza Segnale 1')
plt.xlabel('Frequenza [Hz]')
plt.ylabel('Spettro di potenza')

plt.subplot(3, 1, 2)
plt.loglog(f2, p2, color='orange')
plt.title('Spettro di potenza Segnale 2')
plt.xlabel('Frequenza [Hz]')
plt.ylabel('Spettro di potenza')

plt.subplot(3, 1, 3)
plt.loglog(f3, p3, color='green')
plt.title('Spettro di potenza Segnale 3')
plt.xlabel('Frequenza [Hz]')
plt.ylabel('Spettro di potenza')
plt.tight_layout()
plt.show()