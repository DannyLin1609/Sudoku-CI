# Sudoku inlezen
sudoku = []

with open("Sudoku_puzzels_2627.txt", "r") as bestand:
    for regel in bestand:
        rij = []

        for cijfer in regel.strip():
            rij.append(int(cijfer))

        sudoku.append(rij)

# Gefixeerde vakjes bijhouden
gefixeerd = []

for rij in range(9):
    gefixeerd.append([False] * 9) # 9x9 array met alleen lege vakken

for rij in range(9):
    for kolom in range(9):
        if sudoku[rij][kolom] != 0:
            gefixeerd[rij][kolom] = True # vakje is fixed en mag niet veranderen

Hillclimb(h, t): 
    t_new = 
