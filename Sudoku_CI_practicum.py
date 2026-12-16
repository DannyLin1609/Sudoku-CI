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
    fouten += 9 - len(aantal_niet_dubbele)

    return fouten


def evalueer_kolom(sudoku, rij):
    aantal_niet_dubbele = set(sudoku[rij][kolom] for rij in range(9))
    fouten += 9 - len(aantal_niet_dubbele)

    return fouten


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
    t_new = 



for nummer in range(len(sudokus)):
    print("Sudoku", nummer + 1)

    for rij in sudokus[nummer]:
        print(rij)

    print()
