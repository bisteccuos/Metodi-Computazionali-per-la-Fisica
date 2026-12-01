import pandas as pd
import numpy as np
import scipy.integrate as integrate
import matplotlib.pyplot as plt

m = 0.5 # Kg
k = 3 # N/m
C = 0.5 # Ns/m

gamma = C/(2*m)
w0 = np.sqrt(k/m)
tau = 1/gamma

# Valore a scelta della pulsazione
wf = 32

# Funzione che forza
def F(w,t,tau):
    return 2*(t/tau)**2*np.exp(-t/tau)

# Equazione: d**2/dt**2 + 2*gamma*dx/dt + w0**2*x - F(t)
def diff(r,t,g,o):
    # r = vettore con variabili r(x,dx/dt)
    # t = variabile di tempo
    # g = costante di attenuazione
    # o = omega
    '''dx/dt = y
    dy/dt = -w0**2*x + F(t)/m
    '''
    dxdt = r[1]
    dydt = -2*g*r[1] -o**2*r[0] + F(wf,t,tau)/m
    return(dxdt,dydt)

tempi = np.linspace(0,50,100)

# Condizioni iniziali
init = (0,0)

# Soluzione
y = integrate.odeint(diff,init,tempi,args=(gamma,w0))
print("Il valore ottenuto e': ",y)

# Grafico di F(t), x(t), v(t)
plt.plot(tempi,F(wf,tempi,tau),color='royalblue',label=('Forza'))
plt.plot(tempi,y,color='orange',label=('Differenziale'))
plt.xlabel('Tempi',fontsize=12)
plt.ylabel('Valori',fontsize=12)
plt.title("Grafico di F(t), x(t), v(t)")
plt.legend()
plt.show()

# Grafico dell'ampiezza di oscillazione massima in funzione di wf
w_gen = np.linspace(0,10,100)
def ampiezza(wf,t):
    # La forza massima è il coefficiente del seno = 2
    A = (2/m) / np.sqrt((w0**2-wf**2)**2 + (4*wf**2*gamma**2))
    return A

plt.plot(w_gen, ampiezza(w_gen,tempi))
plt.title("Grafico dell'ampiezza massima")
plt.xlabel('Pulsazione $w_f$ generata')
plt.ylabel('Ampiezza massima')
plt.show()