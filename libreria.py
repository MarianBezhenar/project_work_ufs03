# =====================================================================
# COSTANTI DI POSIZIONE (Indici degli attributi nel record libro)
# =====================================================================
ISBN = 0
TITOLO = 1
ANNO = 2
PAGINE = 3
VOTO = 4

# =====================================================================
# STRUTTURE DATI
# =====================================================================

libri = [
    ["978-8804668237", "1984", 1949, 328, 4.8],
    ["978-8806216467", "Il nome della rosa", 1980, 503, 4.7],
    ["978-8845929250", "Dune", 1965, 688, 4.6],
    ["978-8820389383", "Clean Code", 2008, 464, 4.9],
    ["978-8845292613", "Il Signore degli Anelli", 1954, 1240, 4.9],
    ["978-8807881558", "Sapiens", 2011, 544, 4.5],
    ["978-8804712345", "Dieci piccoli indiani", 1939, 224, 4.6]
]

sedi = ["Sede Centro", "Sede Nord", "Sede Sud"]
generi = ["Narrativa", "Saggistica", "Tech", "Gialli"]

copie_sedi = [
    [120, 85, 60, 95],   # Riga 0: Sede Centro
    [90,  40, 110, 50],  # Riga 1: Sede Nord
    [150, 70, 35, 80]    # Riga 2: Sede Sud
]


# =====================================================================
# FUNZIONI SUL VETTORE (libri)
# =====================================================================

def libro_piu_lungo(libri):
    if len(libri) == 0:
        return None
    
    indice_max = 0
    for i in range(1, len(libri)):
        if libri[i][PAGINE] > libri[indice_max][PAGINE]:
            indice_max = i
    return libri[indice_max]


def libro_piu_vecchio(libri):
    if len(libri) == 0:
        return None
    
    indice_vecchio = 0
    for i in range(1, len(libri)):
        if libri[i][ANNO] < libri[indice_vecchio][ANNO]:
            indice_vecchio = i
    return libri[indice_vecchio]


def media_voti(libri):
    if len(libri) == 0:
        return 0.0
    
    somma_voti = 0.0
    for i in range(len(libri)):
        somma_voti += libri[i][VOTO]
    return somma_voti / len(libri)


def cerca_per_anno(libri, anno_min):
    risultati = []
    for i in range(len(libri)):
        if libri[i][ANNO] >= anno_min:
            risultati.append(libri[i])
    return risultati


# =====================================================================
# FUNZIONI SULLA MATRICE (copie_sedi)
# =====================================================================

def totale_copie_per_sede(copie_sedi):
    totali_righe = []
    for i in range(len(copie_sedi)):
        somma_riga = 0
        for j in range(len(copie_sedi[i])):
            somma_riga += copie_sedi[i][j]
        totali_righe.append(somma_riga)
    return totali_righe


def genere_meno_copie(copie_sedi, nomi_generi):
    num_righe = len(copie_sedi)
    num_colonne = len(copie_sedi[0])
    totali_colonne = []
    
    for j in range(num_colonne):
        somma_colonna = 0
        for i in range(num_righe):
            somma_colonna += copie_sedi[i][j]
        totali_colonne.append(somma_colonna)
    
    indice_min = 0
    for j in range(1, num_colonne):
        if totali_colonne[j] < totali_colonne[indice_min]:
            indice_min = j
            
    return nomi_generi[indice_min], totali_colonne[indice_min]


# =====================================================================
# BLOCCO DI TEST
# =====================================================================

if __name__ == "__main__":
    lungo = libro_piu_lungo(libri)
    print(f"Libro più lungo: {lungo[TITOLO]} ({lungo[PAGINE]} pagine)")
    
    vecchio = libro_piu_vecchio(libri)
    print(f"Libro più vecchio: {vecchio[TITOLO]} ({vecchio[ANNO]})")
    
    media = media_voti(libri)
    print(f"Media voti: {media:.2f}")
    
    # Dichiarazione della variabile esterna tramite input utente
    anno_scelto = int(input("\nInserisci l'anno minimo di pubblicazione da cercare: "))
    recenti = cerca_per_anno(libri, anno_scelto)
    
    print(f"\nLibri pubblicati dal {anno_scelto} in poi:")
    if len(recenti) == 0:
        print(" - Nessun libro trovato per questo criterio.")
    else:
        for i in range(len(recenti)):
            print(f" - {recenti[i][TITOLO]} ({recenti[i][ANNO]})")
        
    print("\nTotale copie per sede:")
    totali_s = totale_copie_per_sede(copie_sedi)
    for i in range(len(sedi)):
        print(f" - {sedi[i]}: {totali_s[i]} copie")
        
    genere_min, qta_min = genere_meno_copie(copie_sedi, generi)
    print(f"\nGenere con meno copie totali: {genere_min} ({qta_min} copie)")