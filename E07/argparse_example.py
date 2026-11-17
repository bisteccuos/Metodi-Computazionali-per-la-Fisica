#####################################################
# S. Germani (stefano.germani@unipg.it)             #
#                                                   #
# Universià degli Studi di Perugia                  #
# Corso di Metodi Computazionali per la Fisica      #
#---------------------------------------------------#
#                                                   #
#    Esempio utilizzo modulo argparse               #
#                                                   #
#####################################################

import sys,os
import argparse

# DEFINISCO QUALI OPZIONI POSSO PASSARE DA RIGA DI COMANDO
def parse_arguments():
    # Creo un oggetto parser che gestisce le opzioni da riga di comando
    parser = argparse.ArgumentParser(description='Esempio utilizzo argarse.',
                                     usage      ='python3 argparse_example.py  --opzione')
    # Aggiungo le opzioni che voglio gestire
    # Opzione 1 (booleana) se l'utente scrive nel terminale il suo valore diventa True, altrimenti False
    parser.add_argument('-b', '--opzione1',    action='store_true',                     help='Esempio di opzione booleana')
    # Opzione 2 (con valore) se l'utente scrive nel terminale il suo valore diventa quello specificato, altrimenti None
    parser.add_argument('-v', '--opzione2',    action='store',                          help='Esempio di opzione con valore')
    # Opzione 3 (con valore di tipo intero e default) se l'utente scrive nel terminale il suo valore diventa quello specificato, altrimenti il valore di default
    parser.add_argument('-d', '--opzione3',    action='store',  type=int,  default=10,  help='Esempio di opzione con valore tipo e default')
    #Legge i parametri passati dall'utente e li restituisce in un oggetto di tipo Namespace
    return  parser.parse_args()


def main():
    # Controllo delle scelte dell'utente e azioni conseguenti
    args = parse_arguments()

    # print 
    #print(args)

    # Controllo se l'opzione booleana è stata attivata
    if args.opzione1 == True:
        print('---------------------------------------------')
        print('   Opzione 1 = True')
        print('---------------------------------------------')

    # Controllo se è stato passato un valore per l'opzione 2
    if args.opzione2 != None:
        print('---------------------------------------------')
        print('   Valore Opzione2:', args.opzione2)
        print('---------------------------------------------')

    # Controllo se il valore dell'opzione 3 è maggiore di 100
    if args.opzione3 > 100:
        print('---------------------------------------------')
        print('   Valore Opzione3 > 100:')
        print('---------------------------------------------')

# Con la notazione args.opzione<numero> accedo al valore dell'opzione passata da riga di comando


# Se lo script viene eseguito come programma principale, allora eseguo la funzione main()
if __name__ == "__main__":

    main()
