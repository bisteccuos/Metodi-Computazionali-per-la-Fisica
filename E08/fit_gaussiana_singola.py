import pandas as pd
import numpy as np
import scipy.integrate as integrate
import matplotlib.pyplot as plt
import scipy.optimize
# ESTRAGGO I DATI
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
# --------------------------------------------------------------------
bin = 120
range = (2.9,3.3)

# Istogramma della massa invariante calcolata in un intervallo ristretto intorno al picco più alto
plt.figure(figsize=(10,6))
# Indicativamente vedo dove mi stampa il picco e si assesta tra i valori di massa_inv 3.0 - 3.3
plt.hist(massa_inv,bins=120,range=(2.9,3.3),color='red',edgecolor='black')
plt.xlabel('Massa invariante',fontsize=12)
plt.ylabel('Numero di eventi',fontsize=12)
plt.title('Zoom sul picco',fontsize=12)
plt.grid(True,alpha=0.3)
plt.show()

# Definisco una funzione di fit Gaussiana + polinomiale di 1 grado
def f_g1(x,A,mu,sigma,p0,p1):
    gauss = A*np.exp(-((x-mu)**2) / (2*sigma**2))
    polinomiale = p0*x + p1
    return gauss+polinomiale

counts,n_bin = np.histogram(massa_inv,bins = bin,range = range)
bin_centre = (n_bin[:-1] + n_bin[1:]) / 2

# Definisco funzione
def f_g1(x, A, mu, sigma, p0, p1):
    gauss = A * np.exp(-((x - mu)**2) / (2 * sigma**2))
    polinomiale = p0 * x + p1
    return gauss + polinomiale

p0_guess = [max(counts) - min(counts), 3.09, 0.03, 0, 50]
popt, pcov = curve_fit(f_g1, bin_centre, counts, p0=p0_guess)
perr = np.sqrt(np.diag(pcov))
y_fit = f_g1(bin_centre, *popt)
errors = np.sqrt(counts)
errors[errors == 0] = 1

residui = counts - y_fit
pulls = residui / errors

chi2 = np.sum(pulls**2)
ndf = len(bin_centre) - len(popt)
chi2_ndf = chi2 / ndf