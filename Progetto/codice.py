import numpy as np
import matplotlib.pyplot as plt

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
        print("CONFIGURAZIONE SISTEMA PET")
        print("="*45)
        print(f"Raggio dell'anello       {self.raggio_anello} cm")
        print(f"Numero di pixel          {self.numero_pixel}")
        print(f"Risoluzione temporale    {self.ris_temporale_ns} ns")
        print(f"Numero rivelatori        {self.n_rivelatori}")
        print(f"Inclinazione             {self.inclinazione_deg} gradi")
        print("="*45 + "\n")

    # GENERO DOVE AVVIENE IL DECADIMENTO
    def distribuzione_tumore(self, N, centro=(0.0,0.0), sigma=0.01): # qui gli fornisco dei valori di default per il centro e la deviazione standard
        ''' Simulo la posizione di N eventi di decadimento
            concentrati intorno ad un punto centrale e utilizza una
            distribuzione normale con media pari alle coordinate
            del centro e deviazione standard sigma e restituisce le coordinate
            (x,y) dei punti di annichilazione
        '''
        # se avessi voluto rendere più visibile la diffusione spaziale dei decadimenti sarebbe stato meglio usare una sigma più grande, ad esempio 0.5 o 1.0, ma per ora lascio il valore piccolo per simulare un tumore molto localizzato
        x = np.random.normal(centro[0], sigma, N) # genero N coordinate intorno al centro con deviazione standard sigma
        y = np.random.normal(centro[1], sigma, N)
        
        return x, y

    def posizione_rivelatori(self):
        ''' Divide l'angolo giro in fette uguali che sono i n_rivelatori
            e poi converte le coordinate polari in coordinate cartesiane,
            distribuendo i rivelatori lungo la circonferenza
        '''
        # Coordinate (x, y) dei rivelatori disposti circolarmente sull'anello
        # questa riga mi divide l'angolo giro in n_rivelatori fette uguali e restituisce un array di angoli in radianti
        angoli = np.linspace(0, 2 * np.pi, self.n_rivelatori, endpoint=False) 

        ''' dato che il tumore è fissaro a date coordinate, ruotare i rivelatori
        sposta la posizione angolare dei singoli rivelatori lungo la circonferenza
        cambiando quale rivelatore viene colpito da ciascun fotone (angoli + offset)
        '''
        offset = np.radians(self.inclinazione_deg)
        angoli_ruotati = angoli + offset
        x_rev = self.raggio_anello * np.cos(angoli_ruotati)
        y_rev = self.raggio_anello * np.sin(angoli_ruotati)
        return x_rev, y_rev

    # PRENDO CIASCUNO DEI PUNTI x0,y0 PER FAR PARTIRE LA COPPIA DI FOTONI BACK TO BACK
    def emissione_fotoni(self, x0, y0):
        ''' Data una posizione di origine (x0,y0) nel piano,
        estrae un angolo casuale di emissione e calcola il vettore
        direzione del primo fotone e poi imposta il secondo in
        direzione diametralmente opposta
        '''
        angolo = np.random.uniform(0, 2 * np.pi) # 0 incluso, 2pi escluso
        direzione1 = np.array([np.cos(angolo), np.sin(angolo)])
        direzione2 = -direzione1  # back-to-back
        origine = np.array([x0, y0])
        # x0 e y0 me li passo come argomento esterno ogni volta che richiamo il metodo
        
        return origine, direzione1, direzione2

    def fotoni_su_rivelatore(self, origine, direzione):
        ''' Risolvo algebricamente l'intersezione geometrica tra la
            semiretta che è il cammino del fotone dall'origine con un certo
            (vx,vy) e la circonferenza dei rivelatori impostando
            l'equazione di secondo grado in t (distanza percorsa) e se il delta
            è minore di zero restituisce None perchè non c'è intersezione,
            se c'è intersezione calcola il parametro positivo e
            restituisce le coordinate cartesiane esatte del punto in
            cui il fotone ha colpito l'anello di rivelatori
        '''
        # punto di intersezione tra il raggio emesso e la circonferenza dell'anello
        x0, y0 = origine
        vx, vy = direzione
        R = self.raggio_anello
        
        # t^2 + b*t + c = 0
        b = 2 * (x0 * vx + y0 * vy)
        c = x0**2 + y0**2 - R**2
        
        delta = b**2 - 4*c
        if delta < 0:
            return None  # Nessuna intersezione reale non va bene
            
        # soluzione positiva per t
        t = (-b + np.sqrt(delta)) / 2.0
        if t <= 0.0:
            return None
            
        # coordinate del punto d'impatto sul rivelatore
        punto_impatto = origine + t * direzione
        return punto_impatto # (x,y) del punto di impatto sul rivelatore
        
    # Istogramma di densità
    def dens(self,x1,y1,x2,y2,fov=None,n_punti=200):
        if fov is None:
            fov = self.raggio_anello
        x1 = np.asarray(x1,dtype=float)
        x2 = np.asarray(x2,dtype=float)
        y1 = np.asarray(y1,dtype=float)
        y2 = np.asarray(y2,dtype=float)

        if len(x1) == 0:
            mappa = np.zeros((self.numero_pixel, self.numero_pixel),dtype=float)
            return mappa,(-fov,fov,-fov,fov)
        s = np.linspace(0.0,1.0,n_punti)[:,None]
        px = x1[None,:] + s*(x2[None,:] - x1[None,:])
        py = y1[None,:] + s*(y2[None,:] - y1[None,:])

        mappa, _, _ = np.histogram2d(px.ravel(), py.ravel(), bins=self.numero_pixel, range=[[-fov,fov],[-fov,fov]])
        return mappa.T, (-fov,fov,-fov,fov) # trasposto per avere l'orientamento corretto

###########################################################################

''' Crea l'oggetto pet con un dato raggio e un certo numero di
rivelatori secondo lo schema atteso della classee
'''
if __name__ == "__main__": #questa riga mi fa eseguire questo blocco solo quando lancio il file direttamente da python e non quando importo PET config da un altro script
    # Qui creo istanza della classe PETconfig con raggio dell'anello di 40 cm e 128 rivelatori mentre i parametri restanti non citati vengono assunti di default
    pet = PETconfig(raggio_anello=40.0,numero_pixel=256,n_rivelatori=128) # è questa che modifico per fare più configurazioni
    pet.mostra_parametri()

    ''' Stabilisco un set di coordinate posizione tumore (in realtà
    l'utente non le conoscerà) e genero tot punti di annichilazione
    intorno a quel punto
    '''
    centro_reale_tumore = (5.5, -3.2)

    N_eventi = 6000
    x_ann, y_ann = pet.distribuzione_tumore(N=N_eventi, centro=centro_reale_tumore, sigma=0.8)

    ''' Inizializzo le liste vuote che serviranno a memorizzare
    i punti d'impatto dei fotoni sui rivelatori
    '''
    x_rivelatori_1 = []
    y_rivelatori_1 = []
    x_rivelatori_2 = []
    y_rivelatori_2 = []
    
    ''' Il ciclo scorre tutti gli N eventi e per ognuno simula
    l'emissione di due fotoni back to back dal punto di tumore noto
    calcolando dove il primo e il secondo colpiscono l'anello di
    rivelatori; se l'impatto è valido ne salva le coordinate nelle
    liste vuote
    '''
    for i in range(N_eventi):
        '''prendo l'i-esimo punto di decadimento come origine e 
        genero due direzioni opposte per i fotoni:
        '''
        origine, dir1, dir2 = pet.emissione_fotoni(x_ann[i], y_ann[i])

        # Questo mi calcola dove intersecano la circonferenza dell'anello
        imp1 = pet.fotoni_su_rivelatore(origine, dir1)
        imp2 = pet.fotoni_su_rivelatore(origine, dir2)

        # Se ci sono intersezioni valide, salvo le coordinate dei punti d'impatto sui rivelatori
        if imp1 is not None and imp2 is not None:
            x_rivelatori_1.append(imp1[0])
            y_rivelatori_1.append(imp1[1])
            x_rivelatori_2.append(imp2[0])
            y_rivelatori_2.append(imp2[1])

##################################################################

    fov_zoom = 15.0 # da modificare per zoomare o meno la mappa di densità
    mappa, extent = pet.dens(x_rivelatori_1,y_rivelatori_1,x_rivelatori_2,y_rivelatori_2, fov=fov_zoom, n_punti=200)

    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    im = axes[0].imshow(mappa, extent=extent, origin='lower', cmap='hot', interpolation='nearest')
    fig.colorbar(im, ax=axes[0], label='Conteggio')
    axes[0].set_title("Mappa di densità dei fotoni rilevati")
    axes[0].set_xlabel("X (cm)")
    axes[0].set_ylabel("Y (cm)")

    x_rev, y_rev = pet.posizione_rivelatori()
    # Punti disposti a cerchio per i rivelatori
    axes[1].scatter(x_rev, y_rev, color='blue', s=20, label='Rivelatori PET') # s=20 è la dimensione dei punti

    ''' Disegna le linee di risposta collegando con linee grigie
    semitrasparenti 
    '''
    for i in range(min(100, len(x_rivelatori_1))): # limito il disegno al massimo a 100 linee di risposta per non appesantire il grafico
        axes[1].plot([x_rivelatori_1[i], x_rivelatori_2[i]], # traccio il segmento che unisce il punto di impatto del primo fotone con quello del secondo
                     [y_rivelatori_1[i], y_rivelatori_2[i]], 
                     color='gray', alpha=0.15, linewidth=0.5)

    # Indico con una X la posizione del tumore nascosta all'utente
    axes[1].scatter([centro_reale_tumore[0]], [centro_reale_tumore[1]], 
                    color='red', marker='X', s=150, zorder=5, label='Tumore Reale (Nascosto)')

    axes[1].set_title("Simulazione PET")
    axes[1].set_xlabel("X (cm)")
    axes[1].set_ylabel("Y (cm)")
    axes[1].legend()
    axes[1].grid(True, linestyle='--', alpha=0.3)
    axes[1].axis('equal')

    plt.tight_layout()
    plt.show()