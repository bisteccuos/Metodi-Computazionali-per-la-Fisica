# Progetto - Positron Emission Tomography

La Tomografia ad Emissione di Positroni si basa sull'utilizzo di sostanze radioattive che decadono secondo il processo &beta;+ iniettate nel paziente. Il processo &beta;+ avviene quando un protone instabile all'interno del nucleo atomico si trasforma in un neutrone emettendo un positrone (e un neutrino elettronico) che poi annichila con un elettrone generando due fotoni da **511 keV** emessi in direzione diametralmente opposte:

$$p \to n + e^+ + \nu_e$$

$$e^+ + e^- \to \gamma + \gamma$$

I fotoni vengono rivelati da una serie di rivelatori disposti in una corona circolare in cui ci si aspetta che due fotoni vengano rivelati in posizioni diametralmente opposte quasi in contemporanea (*rivelazione in coincidenza*).

Sapendo esattamente quale rivelatore ha colpito il primo fotone e quale ha colpito il secondo, la macchina sa che l'evento di annichilazione deve essere avvenuto da qualche parte lungo la retta che congiunge quei due rivelatori (questa viene detta Line of Response LOR). 

Questa linea però dice solo che il tumore si trova da qualche parte lungo la congiungente, ma non è detta che l'evento di annichilazione sia avvenuto esattamente a metà della retta, per questo quando si ripete il processo per migliaia di volte in pochi secondi ogni singola annichilazione genererà una LOR e, dato che la maggior parte dei decadimenti radioattivi avviene dentro il tumore che è la fonte principale, tutte queste rette potranno essere intersecate e si sovrapporranno proprio sopra al tumore. Dove si accumulano e si sovrappongono a più alta densità si può vedere una sorta di mappa digitale che mostra un hot spot (aka la posizione del tumore).

Per i sistemi con alta risoluzione temporale, la differenza di tempo di volo può fornire informazioni sulla posizione di emissione in quanto la minima differenza nel tempo di arrivo dei due fotoni fornisce un'informazione aggiuntiva che consente di restringere direttamente la posizione del punto di emissione lungo la linea di risposta.

Inoltre lo scanner contiene diversi anelli di rivelatori che registrano le radiazioni rilasciate e i dati vengono raccolti da molti angoli diversi sulla base dei quali i computer producono una serie di immagini bidimensionali a colori da cui si ricostruiscono quelle tridimensionali.
Queste immagini mostrano differenti livelli di attività nelle diverse intensità di colore.

Dettagli Progetto:
Va definito un pacchetto software che permetterà di descrivere un sistema *PET* con caratteristiche (dimensioni, risoluzioni, numero pixel, ...) confgurabili.
Utilizzare il pacchhetto sviluppato per alcuni esempi di configurazione e di risultato diagnostico variando i diversi parametri costruttivi o operativi ricordando che risoluzioni temporali adeguate sono dell'ordine del *ms* o della frazione di *ns*.

Nell'output del progetto attualmente viene plottata una grossa X rossa che però, in teoria, sarebbe la posizione reale del tumore non nota all'utente. Per questo ha molto più senso plottare una o più delle seguenti:
- posizione stimata vs posizione reale + errore;
- mappa di densità in 2D su griglia proiettando le linee su una griglia di dimensione numero_pixel*numero_pixel e mostri l'immagine ricostruita. Ovviamente con più pixel o più eventi a disposizione il picco risulta più definito, mentre con meno eventi o una grande deviazione standard appare tutto più sfocato;
- dimensione/diffusione del tumore che mostra, oltre al centro stimato, la deviazione standard che cresce se il tumore è più diffuso;
- mostrare affiancate due/tre configurazioni e confrontare gli errori di localizzazione.

Quindi nel grafico la X rossa può essere mantenuta come dato noto a priori per valutare l'errore e si può mostrare una mappa di densità ricostruita con errori.

Procedimento:
Costruisco una griglia quadrata di $\mathit{numero\;di\;pixel}\times \mathit{numero\;di\;pixel}$ su una regione di interesse che sta al centro dell'anello oppure addirittura su tutto lo spazio $-[R,R]\times[R,R]$.
È necessario stabilire un campo visivo su entrambi gli assi x e y che sia diviso in numero_pixel celle per lato.
Per ciascuna linea di risposta valida devo campionare k punti lungo il segmento che unisce due punti di impatto sull'anello con \textit{np.linspace(0,1,k)} e incremento di un dato peso (1?) la cella della griglia in cui ciascun punto cade.
Con pochi punti lungo la retta i punti sembrano tutti staccati, con molti punti invece la striscia sembra più realistica.
Per visualizzare tutto uso \text{plt.imshow(...,origin="lower",extent=[-R,R,-R,R],cmap="hot")}.