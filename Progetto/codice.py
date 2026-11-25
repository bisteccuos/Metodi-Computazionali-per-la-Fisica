import numpy as np
import matplotlib.pyplot as plt

# PARTE 1

''' Dichiaro la classe PETconfig per configurare le caratteristiche
della macchina
'''
class PETconfig:
    ''' Metodo costruttore della classe eseguito ogni volta
    che lancio il progetto
    '''
    def __init__(  
        self,        
        raggio_anello: float = 40.0,
        numero_pixel: int = 512,
        ris_temporale_ns: float = 0.3,
        inclinazione_deg: float = 0.0,
        n_rivelatori: int = 128
    ):
        ''' Prende i valori in input e li salva dentro
        l'oggetto self rendendoli accessibili a tutti
        gli altri metodi della classe
        '''
        self.raggio_anello = raggio_anello
        self.numero_pixel = numero_pixel
        self.ris_temporale_ns = ris_temporale_ns
        self.inclinazione_deg = inclinazione_deg    
        self.n_rivelatori = n_rivelatori
        
    def mostra_parametri(self):   
        print("\n" + "="*45)
        print("        CONFIGURAZIONE SISTEMA PET")
        print("="*45)
        print(f"    Raggio dell'anello       {self.raggio_anello} cm")
        print(f"    Numero di pixel          {self.numero_pixel}")
        print(f"    Risoluzione temporale    {self.ris_temporale_ns} ns")
        print(f"    Inclinazione anello      {self.inclinazione_deg} deg")
        print(f"    Numero rivelatori        {self.n_rivelatori}")
        print("="*45 + "\n")

    ''' Simulo la posizione di N eventi di decadimento
    concentrati intorno ad un punto centrale e utilizza una
    distribuzione normale con media pari alle coordinate
    del centro e deviazione standard sigma e restituisce le coordinate
    (x,y) dei punti di annichilazione
    '''
    def distribuzione_tumore(self, N, centro=(0,0), sigma=0.01):
        x = np.random.normal(centro[0], sigma, N)
        y = np.random.normal(centro[1], sigma, N)
        
        return x, y

    ''' Divide l'angolo giro in fette uguali che sono i n_rivelatori
    e poi converte le coordinate polari in coordinate cartesiane,
    distribuendo i rivelatori lungo la circonferenza
    '''
    def posizione_rivelatori(self):
        # Coordinate (x, y) dei rivelatori disposti circolarmente sull'anello
        angoli = np.linspace(0, 2 * np.pi, self.n_rivelatori, endpoint=False) 
        x_rev = self.raggio_anello * np.cos(angoli)
        y_rev = self.raggio_anello * np.sin(angoli)
        
        return x_rev, y_rev

    ''' Data una posizione di origine (x_0,y_=) nel piano,
    estrae un angolo casuale di emissione e calcola il vettore
    direzione del primo fotone e poi imposta il secondo in
    direzione diametralmente opposta
    '''
    def emissione_fotoni(self, x0, y0):
        angolo = np.random.uniform(0, 2 * np.pi)
        direzione1 = np.array([np.cos(angolo), np.sin(angolo)])
        direzione2 = -direzione1  # back-to-back
        origine = np.array([x0, y0])
        
        return origine, direzione1, direzione2

    ''' Risolvo algebricamente l'intersezione geometrica tra la
    semiretta che è il cammino del fotone dall'origine con un certo
    (vx,vy) e la circonferenza dei rivelatori impostando
    l'equazione di secondo grado in t (distanza percorsa) e se il delta
    è minore di zero restituisce None perchè non c'è intersezione,
    se c'è intersezione calcola il parametro positivo e
    restituisce le coordinate cartesiane esatte del punto in
    cui il fotone ha colpito l'anello di rivelatori
    '''
    def fotoni_su_rivelatore(self, origine, direzione):
        # punto di intersezione tra il raggio emesso e la circonferenza dell'anello
        x0, y0 = origine
        vx, vy = direzione
        R = self.raggio_anello
        
        # t^2 + b*t + c = 0
        b = 2 * (x0 * vx + y0 * vy)
        c = x0**2 + y0**2 - R**2
        
        delta = b**2 - 4*c
        if delta < 0:
            return None  # Nessuna intersezione non va bene
            
        # soluzione positiva per t
        t = (-b + np.sqrt(delta)) / 2.0
        
        # coordinate del punto d'impatto sul rivelatore
        punto_impatto = origine + t * direzione
        return punto_impatto
    
    ''' Genero i punti di decadimento nella zona tumorale simulata
    richiamando la funzione distribuzione_tumore
    '''
    def annichilazione(self, N, centro=(0,0), sigma=0.01):
        x_ann, y_ann = self.distribuzione_tumore(N, centro, sigma)
        return x_ann, y_ann

#####################################################################
