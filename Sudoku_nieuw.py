
import random
import time


# Sudokus inlezen
def lees_sudokus(bestandsnaam):
    """Leest een tekstbestand in en returnt een lijst van 9x9 sudokus"""

    cijfers = []

    with open(bestandsnaam, "r") as bestand:
        for regel in bestand:

            # Sla de regels met Grid-nummers over
            if regel.strip().startswith("Grid"):
                continue

            # Lees alle cijfers uit de regel
            for teken in regel:
                if teken.isdigit():
                    cijfers.append(int(teken))

    sudokus = []

    # Iedere Sudoku bestaat uit 81 cijfers
    for begin in range(0, len(cijfers), 81):

        if len(cijfers[begin:begin + 81]) != 81:
            raise ValueError("Sudoku bevat niet precies 81 cijfers.")

        sudoku = []

        # Maak 9 rijen van ieder 9 cijfers
        for rij in range(9):
            beginrij = begin + rij * 9
            sudoku.append(cijfers[beginrij:beginrij + 9])

        sudokus.append(sudoku)

    return sudokus


# Sudoku kopieren
def kopieer_sudoku(sudoku):
    """"Maakt een kopie van een 9x9 sudoku en returnt deze gekopieerde lijst"""

    kopie = []

    for rij in sudoku:
        kopie.append(rij[:])

    return kopie


# Begintoestand maken
def maak_begin_sudoku(sudoku):
    """Vult lege vakjes per 3x3-blok willekeurig aan en returnt een tuple van de sudoku en matrix met gefixeerde vakjes"""
    
    sudoku = kopieer_sudoku(sudoku)

    # Houd bij welke vakjes oorspronkelijk ingevuld waren
    gefixeerd = []

    for rij in range(9):
        gefixeerd.append([False] * 9)

    for rij in range(9):
        for kolom in range(9):

            if sudoku[rij][kolom] != 0:
                gefixeerd[rij][kolom] = True

    # Vul ieder 3x3-blok afzonderlijk
    for blokrij in range(3):
        for blokkolom in range(3):

            # Bepaal de beginpositie van het blok
            beginrij = blokrij * 3
            beginkolom = blokkolom * 3

            # Begin met alle mogelijke cijfers
            ontbrekend = list(range(1, 10))

            # Verwijder de cijfers die al in het blok staan
            for rij in range(beginrij, beginrij + 3):
                for kolom in range(beginkolom, beginkolom + 3):

                    if sudoku[rij][kolom] != 0:

                        if sudoku[rij][kolom] in ontbrekend:
                            ontbrekend.remove(sudoku[rij][kolom])
                        else:
                            raise ValueError("Dubbel cijfer in een 3x3-blok.")

            # Schud de ontbrekende cijfers willekeurig
            random.shuffle(ontbrekend)

            index = 0

            # Vul de lege vakjes
            for rij in range(beginrij, beginrij + 3):
                for kolom in range(beginkolom, beginkolom + 3):

                    if sudoku[rij][kolom] == 0:
                        sudoku[rij][kolom] = ontbrekend[index]
                        index += 1

    return sudoku, gefixeerd


# Evaluatiefunctie
def evalueer_rij(sudoku, rij):
     """Telt hoeveel cijfers van 1 t/m 9 ontbreken in een geselecteerde rij en returnt deze score"""
    
    score = 0

    for cijfer in range(1, 10):

        if cijfer not in sudoku[rij]:
            score += 1

    return score


def evalueer_kolom(sudoku, kolom):
    """Telt hoeveel cijfers van 1 t/m 9 ontbreken in een geselecteerde kolom en returnt deze score"""
    
    score = 0
    
    for cijfer in range(1, 10):

        aanwezig = False

        for rij in range(9):

            if sudoku[rij][kolom] == cijfer:
                aanwezig = True

        if not aanwezig:
            score += 1

    return score


def evalueer_sudoku(sudoku):
    """"Berekent het totaal aantal ontbrekende cijfers van alle rijen en kolommen door middel van evalueer_rij en evalueer_kolom en returnt deze score"""
    score = 0

    # Tel de ontbrekende cijfers in alle rijen
    for rij in range(9):
        score += evalueer_rij(sudoku, rij)

    # Tel de ontbrekende cijfers in alle kolommen
    for kolom in range(9):
        score += evalueer_kolom(sudoku, kolom)

    return score


def maak_swaps(gefixeerd):
    """Maakt alle mogelijke paren van vrije vakjes per 3x3-blok voor alle mogelijke swaps en returnt een lijst van 9 swaplijsten."""
    swaps_per_blok = []

    for blokrij in range(3):
        for blokkolom in range(3):

            beginrij = blokrij * 3
            beginkolom = blokkolom * 3

            vrije_vakjes = []

            # Zoek alle niet-gefixeerde vakjes in het blok
            for rij in range(beginrij, beginrij + 3):
                for kolom in range(beginkolom, beginkolom + 3):

                    if not gefixeerd[rij][kolom]:
                        vrije_vakjes.append((rij, kolom))

            swaps = []

            # Maak alle mogelijke combinaties van twee vakjes
            for i in range(len(vrije_vakjes)):
                for j in range(i + 1, len(vrije_vakjes)):

                    vakje1 = vrije_vakjes[i]
                    vakje2 = vrije_vakjes[j]

                    swaps.append((vakje1, vakje2))

            swaps_per_blok.append(swaps)

    return swaps_per_blok


def score_na_swap(sudoku, huidige_score, vakje1, vakje2):
    """Berekent de score na een tijdelijke swap van twee vakjes en returnt de nieuwe totale score"""
    rij1, kolom1 = vakje1
    rij2, kolom2 = vakje2

    # Bepaal welke rijen en kolommen veranderen
    betrokken_rijen = [rij1]
    betrokken_kolommen = [kolom1]

    if rij2 != rij1:
        betrokken_rijen.append(rij2)

    if kolom2 != kolom1:
        betrokken_kolommen.append(kolom2)

    # Bereken de oude score van de betrokken rijen en kolommen
    oude_score = 0

    for rij in betrokken_rijen:
        oude_score += evalueer_rij(sudoku, rij)

    for kolom in betrokken_kolommen:
        oude_score += evalueer_kolom(sudoku, kolom)

    # Voer de swap tijdelijk uit
    sudoku[rij1][kolom1], sudoku[rij2][kolom2] = sudoku[rij2][kolom2], sudoku[rij1][kolom1]

    # Bereken de nieuwe score van alleen de betrokken rijen en kolommen
    nieuwe_score = 0

    for rij in betrokken_rijen:
        nieuwe_score += evalueer_rij(sudoku, rij)

    for kolom in betrokken_kolommen:
        nieuwe_score += evalueer_kolom(sudoku, kolom)

    # Zet de Sudoku terug naar de oorspronkelijke toestand
    sudoku[rij1][kolom1], sudoku[rij2][kolom2] = sudoku[rij2][kolom2], sudoku[rij1][kolom1]

    # Bereken de nieuwe totale score
    return huidige_score - oude_score + nieuwe_score



def voer_swap_uit(sudoku, vakje1, vakje2):
     """Verwisselt de waarden van twee vakjes in de sudoku en returnt None"""
    rij1, kolom1 = vakje1
    rij2, kolom2 = vakje2

    sudoku[rij1][kolom1], sudoku[rij2][kolom2] = sudoku[rij2][kolom2], sudoku[rij1][kolom1]


def hill_climbing(sudoku, swaps_per_blok, max_plateau_stappen):
    """Verbetert de sudoku met swaps per blok en returnt een tuple van de sudoku, huidige score en het aantal stappen"""
    
    huidige_score = evalueer_sudoku(sudoku)

    plateau_stappen = 0
    aantal_stappen = 0

    while huidige_score > 0 and plateau_stappen < max_plateau_stappen:

        # Kies willekeurig een van de negen blokken
        blok = random.randrange(9)

        mogelijke_swaps = swaps_per_blok[blok]

        # Verdergaan als er geen mogelijke swaps zijn
        if len(mogelijke_swaps) == 0:
            plateau_stappen += 1
            aantal_stappen += 1
            continue

        beste_score = float("inf")
        beste_swaps = []

        # Probeer alle mogelijke swaps in het gekozen blok
        for vakje1, vakje2 in mogelijke_swaps:

            score = score_na_swap(sudoku, huidige_score, vakje1, vakje2)

            # Bewaar de beste swap(s)
            if score < beste_score:
                beste_score = score
                beste_swaps = [(vakje1, vakje2)]

            elif score == beste_score:
                beste_swaps.append((vakje1, vakje2))

        # Accepteer alleen een verbetering of gelijke score
        if beste_score <= huidige_score:

            # Kies willekeurig uit de beste swaps
            gekozen_swap = random.choice(beste_swaps)

            voer_swap_uit(sudoku, gekozen_swap[0], gekozen_swap[1])

            # Controleer of de score verbeterd is
            if beste_score < huidige_score:
                plateau_stappen = 0

            else:
                plateau_stappen += 1

            huidige_score = beste_score

        else:

            # Geen verbetering mogelijk in dit blok
            plateau_stappen += 1

        aantal_stappen += 1

    return sudoku, huidige_score, aantal_stappen



def random_walk(sudoku, swaps_per_blok, S):
    """Voert S willekeurige swaps uit binnen 3x3 blokken en returnt de aangepaste sudoku als lijst"""
    
    # Zoek welke blokken minstens een mogelijke swap hebben
    mogelijke_blokken = []

    for blok in range(9):

        if len(swaps_per_blok[blok]) > 0:
            mogelijke_blokken.append(blok)

    # Voer S willekeurige swaps uit
    for stap in range(S):

        if len(mogelijke_blokken) == 0:
            break

        # Kies een willekeurig blok
        blok = random.choice(mogelijke_blokken)

        # Kies een willekeurige swap uit dat blok
        gekozen_swap = random.choice(swaps_per_blok[blok])

        # Voer de swap uit zonder de score te controleren
        voer_swap_uit(sudoku, gekozen_swap[0], gekozen_swap[1])

    return sudoku


def iterated_local_search(sudoku, gefixeerd, S, max_herstarts, max_plateau_stappen):
    """Combineert hill climbing en random walk en returnt een tuple van de beste toestand, beste score en totaal aantal stappen en herstarts"""
    
    swaps_per_blok = maak_swaps(gefixeerd)

    # Begin met hill-climbing
    sudoku, score, stappen = hill_climbing(sudoku, swaps_per_blok, max_plateau_stappen)

    totaal_stappen = stappen

    # Bewaar de beste oplossing die tot nu toe gevonden is
    beste_sudoku = kopieer_sudoku(sudoku)
    beste_score = score

    aantal_herstarts = 0

    # Herhaal zolang er nog geen oplossing gevonden is
    while beste_score > 0 and aantal_herstarts < max_herstarts:

        aantal_herstarts += 1

        # Voer S willekeurige swaps uit
        sudoku = random_walk(sudoku, swaps_per_blok, S)

        # Bereken de nieuwe score na de random-walk
        score = evalueer_sudoku(sudoku)

        # Voer opnieuw hill-climbing uit
        sudoku, score, stappen = hill_climbing(sudoku,swaps_per_blok,max_plateau_stappen)

        totaal_stappen += stappen

        # Bewaar de beste gevonden Sudoku
        if score < beste_score:
            beste_score = score
            beste_sudoku = kopieer_sudoku(sudoku)

    return (beste_sudoku, beste_score, totaal_stappen, aantal_herstarts)


def print_sudoku(sudoku):
    """Print een 9x9 sodoku in een overzichtelijk sudoku formaat"""
    for rij in range(9):

        if rij % 3 == 0 and rij != 0:
            print("------+-------+------")

        for kolom in range(9):

            if kolom % 3 == 0 and kolom != 0:
                print("|", end=" ")

            print(sudoku[rij][kolom], end=" ")

        print()



# Parameters die je kunt aanpassen
S = 10
MAX_HERSTARTS = 200
MAX_PLATEAU_STAPPEN = 100

# Lees alle Sudoku-puzzels in
sudokus = lees_sudokus("Sudoku_puzzels_2627.txt")

# Los iedere Sudoku afzonderlijk op
for nummer, oorspronkelijke_sudoku in enumerate(sudokus, start=1):

    print("SUDOKU", nummer)

    # Maak een willekeurige begintoestand
    sudoku, gefixeerd = maak_begin_sudoku(oorspronkelijke_sudoku)

    print("\nBegintoestand:")
    print_sudoku(sudoku)

    begin_score = evalueer_sudoku(sudoku)

    print("\nScore begintoestand:", begin_score)

    # Meet de rekentijd
    starttijd = time.perf_counter()

    # Voer Iterated Local Search uit
    oplossing, eind_score, stappen, herstarts = iterated_local_search(sudoku, gefixeerd, S, MAX_HERSTARTS, MAX_PLATEAU_STAPPEN)

    eindtijd = time.perf_counter()

    # Toon het resultaat
    print("\nResultaat:")
    print_sudoku(oplossing)

    print("\nEindscore:", eind_score)
    print("Aantal hill-climbing stappen:", stappen)
    print("Aantal herstarts:", herstarts)
    print("Rekentijd:", round(eindtijd - starttijd, 3), "seconden")

    if eind_score == 0:
        print("Sudoku succesvol opgelost!")
    else:
        print("Geen oplossing gevonden binnen de ingestelde limieten.")

    print()
