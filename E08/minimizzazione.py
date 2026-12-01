import pandas as pd
import numpy as np
import scipy.integrate as integrate
import matplotlib.pyplot as plt

# Variabili di nostro interesse: E1, E2, (px1,py1,pz1) e (px2,py2,pz2)
dataset = pd.read_csv('http://opendata.cern.ch/record/5203/files/Jpsimumu.csv')

# Calcolo della massa invariante per ogni evento
# Prima mi creo i dataset
E1 = dataset['E1']
E2 = dataset['E2']
px1, py1, pz1 = dataset['px1'], dataset['py1'],dataset['pz1']
px2, py2, pz2 = dataset['px2'], dataset['py2'], dataset['pz2']

# Sommo energie e momenti sui tre assi
Etot = E1 + E2
pxtot = px1 + px2
pytot = py1 + py2
pztot = pz1 + pz2

massa_inv = np.sqrt(Etot**2 - (pxtot**2 + pytot**2 + pztot**2))
# Istogramma della massa invariante calcolata
plt.figure(figsize=(10,6))
plt.hist(massa_inv,bins=150,range=(2.0,5.0),color='blue',edgecolor='black')
plt.xlabel('Massa invariante',fontsize=12)
plt.ylabel('Spettro di massa invariante',fontsize=12)
plt.grid(True,alpha=0.3)
plt.show()

# Istogramma della massa invariante calcolata in un intervallo ristretto intorno al picco più alto
plt.figure(figsize=(10,6))
# Indicativamente vedo dove mi stampa il picco e si assesta tra i valori di massa_inv 3.0 - 3.3
plt.hist(massa_inv,bins=120,range=(2.9,3.3),color='red',edgecolor='black')
plt.xlabel('Massa invariante',fontsize=12)
plt.ylabel('Numero di eventi',fontsize=12)
plt.title('Zoom sul picco',fontsize=12)
plt.grid(True,alpha=0.3)
plt.show()

''' Quando lo ho stampato mi sono accorta che
con l'intervallo [3.0,3.3] in realtà il pico risulta
un pochino decentrato, quindi forse è meglio lavorare
nell'intervallo [2.9,3.3]'''