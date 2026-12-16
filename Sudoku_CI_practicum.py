import random

# Sudokus inlezen
sudokus = []

with open("Sudoku_puzzels_2627.txt", "r") as bestand:
    for regel in bestand:
        if regel.startswith("Grid"):
            continue

        cijfers = regel.split()

        if cijfers:
            sudoku = []

            for begin in range(0, 81, 9): # loop door lijst in stapjes van 9
                rij = [] # voeg 9 cijfers toe aan nieuwe lijst

                for cijfer in cijfers[begin:begin + 9]:
                    rij.append(int(cijfer)) # zet cijfers om naar integers

                sudoku.append(rij)

            sudokus.append(sudoku)


for sudoku in sudokus:

    # Gefixeerde vakjes bijhouden
    gefixeerd = []

    for rij in range(9):
        gefixeerd.append([False] * 9) # 9x9 array met alleen lege vakken

    for rij in range(9):
        for kolom in range(9):
            if sudoku[rij][kolom] != 0:
                gefixeerd[rij][kolom] = True # vakje is gefixeerd en mag niet veranderen

    # vul lege vakjes in ieder 3x3 blok met willekeurige cijfers die nog ontbreken
    for blokrij in range(3):
        for blokkolom in range(3):

            # bepaal beginpositie van 3x3 blok
            beginrij = blokrij * 3
            beginkolom = blokkolom * 3

            ontbrekend = list(range(1, 10)) # lijst met cijfers 1-9

            # zoek ontbrekende cijfers
            for rij in range(beginrij, beginrij + 3):
                for kolom in range(beginkolom, beginkolom + 3):
                    if sudoku[rij][kolom] != 0:
                        ontbrekend.remove(sudoku[rij][kolom]) # verwijder gefixeerde getallen uit de lijst

            random.shuffle(ontbrekend)

            index = 0

            for rij in range(beginrij, beginrij + 3):
                for kolom in range(beginkolom, beginkolom + 3):
                    if sudoku[rij][kolom] == 0:
                        sudoku[rij][kolom] = ontbrekend[index] # vul lege vakje met cijfer op huidige positie in de lijst
                        index += 1 # volgende cijfer uit de lijst

def evalueer_hele_sudoku(sudoku):
    fouten = 0
    for rij in range(9):
        aantal_niet_dubbele = set(sudoku[rij])
        fouten += 9 - len(aantal_niet_dubbele)
    
    for kolom in range(9):
        aantal_niet_dubbele = set(sudoku[rij][kolom] for rij in range(9))
        fouten += 9 - len(aantal_niet_dubbele)

    return fouten


def evalueer_rij(sudoku, rij):
    aantal_niet_dubbele = set(sudoku[rij])
    return 9 - len(aantal_niet_dubbele)


def evalueer_kolom(sudoku, rij):
    aantal_niet_dubbele = set(sudoku[rij][kolom] for rij in range(9))
    return 9 - len(aantal_niet_dubbele)


def evalueer_betrokken(sudoku, rij1, kolom1, rij2, kolom2):
    fouten = 0

    for rij in set([rij1, rij2]):
        fouten += evalueer_rij(sudoku, rij)
    
    for kolom in set([kolom1, kolom2]):
        fouten += evalueer_kolom(sudoku, kolom)

    return fouten


def vrije_vakken_in_blok(gefixeerd, blokrij, blokkolom):
    """Voor niet-gefixeerde vakken in een blok"""
    beginrij = blokrij * 3
    beginkolom = blokkolom * 3
    vrije = []

    for r in range(beginrij, beginrij + 3):
        for k in range(beginkolom, beginkolom + 3):
            if not gefixeerd[r][k]:
                vrije.append((r, k))

    return vrije


def hillclimb(sudoku, gefixeerd, max_iter_zonder_verbetering=100, max_iter=100000): 
    score = evalueer_hele_sudoku(sudoku)
    iter_zonder_verbetering = 0
    random_walk = False
    
    for iter in range(max_iter):
        if score == 0:
            break
        
        # kies willekeurig 3x3 blok
        blokrij = random.randrange(3)
        blokkolom = random.randrange(3)

        vrije = vrije_vakken_in_blok(gefixeerd, blokrij, blokkolom)

        beste_score = score
        beste_swap = None 

        for i in range(len(vrije)):
            for j in range(i + 1, len(vrije)):
                rij1, kolom1 = vrije[i]
                rij2, kolom2 = vrije[j]

                # verwissel twee cijfers
                sudoku[rij1][kolom1], sudoku[rij2][kolom2] = sudoku[rij2][kolom2], sudoku[rij1][kolom1]

                # bereken nieuwe score
                nieuwe_score = evalueer_hele_sudoku(sudoku)

                # zet swap terug
                sudoku[rij1][kolom1], sudoku[rij2][kolom2] = sudoku[rij2][kolom2], sudoku[rij1][kolom1]

                # bewaar beste swap
                if nieuwe_score < beste_score:
                    beste_score = nieuwe_score
                    beste_swap = (rij1, kolom1, rij2, kolom2)
                
                elif nieuwe_score == beste_score and beste_swap is None:
                    beste_swap = (rij1, kolom1, rij2, kolom2)

        # stop als er geen mogelijke swap is    
        if beste_swap is None:
            break

        # voer beste swap uit
        rij1, kolom1, rij2, kolom2 = beste_swap

        sudoku[rij1][kolom1], sudoku[rij2][kolom2] = sudoku[rij2][kolom2], sudoku[rij1][kolom1]

        # controleer of er verbetering is
        if beste_score < score:
            iter_zonder_verbetering = 0
        else:
            iter_zonder_verbetering += 1

        score = beste_score

        # stop als er te lang geen verbetering is
        if iter_zonder_verbetering >= max_iter_zonder_verbetering:
            random_walk = True
            break

    return sudoku, score

def do_random_walk(sudoku, score, random_walk):
    if random_walk == True:
        
    


for nummer in range(len(sudokus)):
    print("Sudoku", nummer + 1)

    for rij in sudokus[nummer]:
        print(rij)

    print()
