import argparse
import numpy as np
import scipy.integrate as integrate
import matplotlib.pyplot as plt

# Utilizzo il modulo argparse per permettere all'utente di scegliere le opzioni sul potenziale da visualizzare

# Definisco la massa
m = 1.0

# Definisco la funzione V(x) del potenziale
def V(x, tipo='x^6'):
    if tipo == 'x^6':
        k = 0.1
        return k * (x**6)
    elif tipo == 'kx^2':
        k = 0.1
        return k * (x**2)
    elif tipo == 'kx^4':
        k = 0.1
        return k * (x**4)
    elif tipo == 'k|x|^(3/2)':
        k = 0.1
        return k * (np.abs(x)**(3/2))
    else:
        raise ValueError(f"Potenziale '{tipo}' non riconosciuto")

def parse_arguments():
    parser = argparse.ArgumentParser(description='Calcolo del periodo di oscillazione')
    # Aggiungiamo un argomento per scegliere il tipo di potenziale (es: 'x^6', 'x^2', 'kx^4', 'k|x|^(3/2)')
    parser.add_argument('-p', '--potenziale', type=str, default='x^6', help='Tipo di potenziale')
    # Aggiungiamo un argomento per il valore massimo di x0
    parser.add_argument('-x', '--x0_max', type=float, default=3.0, help='Valore massimo di x0')
    return parser.parse_args()

# Funzione V(x0) del potenziale
def periodo(x0, tipo):
    # creo array di punti x
    x_val = np.linspace(0, x0*0.999, 100)
    den = np.sqrt(V(x0, tipo) - V(x_val, tipo))
    integranda = 1 / den

    integrale = integrate.simpson(y=integranda, x=x_val)

    T = np.sqrt(8*m)*integrale

    print(f"Per x0 = {x0:.2f} il periodo è T = {T:.4f}")
    return T

def main():
    args = parse_arguments()
    print(f"Sto eseguendo la simulazione per il potenziale: {args.potenziale} con x0 fino a {args.x0_max}")

    # parto da 0.1 per la generazione delle x così che evito errore per x0=0
    x0_array = np.linspace(0.1, args.x0_max, 30)
    T_array = [periodo(x0, args.potenziale) for x0 in x0_array]

    # grafico del periodo in funzione di x_0
    plt.figure(figsize=(9, 5))
    plt.plot(x0_array, T_array, 'o-', color='crimson', linewidth=2, markersize=5)
    plt.xlabel('Punto di partenza $x_0$', fontsize=12)
    plt.ylabel('Periodo $T$',fontsize=12)
    plt.title(f'Periodo $T$ in funzione di $x_0$ (Potenziale: {args.potenziale})', fontsize=14)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.show()

if __name__ == '__main__':
    main()