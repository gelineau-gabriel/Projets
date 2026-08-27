"""
Projet Sudoku MPSI
Composition du groupe de colle :GELINEAU Gabriel
                                GHALIMI Noam
                                MITANCHEZ Zoltan

"""

from copy import deepcopy
from random import randint
from os.path import exists

####################### AFFICHAGE GRILLE #########################

def afficher_grille(sudoku):
    """
    Affiche le sudoku "proprement"
    """
    res = ''
    for i in range(len(sudoku)):
        chaine = str(sudoku[i])
        j = 0
        while j < len(chaine):
            if chaine[j] == '0':
                chaine = chaine[:j] + ' ' + chaine[j + 1:]
                j += 1
            elif chaine[j] == ',':
                chaine = chaine[:j] + chaine[j + 1:]
            else:
                j += 1
        chaine = '|' + chaine[1:6] + '|' + chaine[7:12] + '|' + chaine[13:18] + '|\n'
        if i in [0, 3, 6]:
            res += 19 * '—' + '\n'
        res += chaine
    res += 19 * '—'
    print(res)


####################### PROJET #########################


sudokuf = [[1, 3, 9, 6, 5, 4, 2, 8, 7],
           [2, 6, 5, 7, 9, 8, 4, 3, 1],
           [7, 8, 4, 1, 3, 2, 5, 6, 9],
           [5, 9, 3, 4, 7, 6, 8, 1, 2],
           [8, 4, 1, 5, 2, 3, 7, 9, 6],
           [6, 2, 7, 9, 8, 1, 3, 5, 4],
           [9, 5, 2, 8, 1, 7, 6, 4, 3],
           [4, 7, 8, 3, 6, 9, 1, 2, 5],
           [3, 1, 6, 2, 4, 5, 9, 7, 8]]
sudoku0 = [[1, 0, 0, 0, 0, 4, 0, 8, 0],
           [2, 6, 5, 0, 9, 8, 0, 0, 0],
           [7, 8, 0, 0, 0, 2, 5, 6, 0],
           [0, 0, 3, 0, 0, 0, 0, 1, 0],
           [8, 4, 1, 0, 0, 0, 7, 9, 6],
           [0, 2, 0, 0, 0, 0, 3, 0, 0],
           [0, 5, 2, 8, 0, 0, 0, 4, 3],
           [0, 0, 0, 3, 6, 0, 1, 2, 5],
           [0, 1, 0, 2, 0, 0, 0, 0, 8]]
sudoku1 = [[1, 3, 9, 5, 7, 4, 2, 8, 0],
           [2, 6, 5, 0, 9, 8, 0, 0, 0],
           [7, 8, 0, 0, 0, 2, 5, 6, 0],
           [0, 0, 3, 0, 0, 0, 0, 1, 0],
           [8, 4, 1, 0, 0, 0, 7, 9, 6],
           [0, 2, 0, 0, 0, 0, 3, 0, 0],
           [0, 5, 2, 8, 0, 0, 0, 4, 3],
           [0, 0, 0, 3, 6, 0, 1, 2, 5],
           [0, 1, 0, 2, 0, 0, 0, 0, 8]]

chiffres=["0","1","2","3","4","5","6","7","8","9"]
def jeu_complet():
    """
    contient le jeu entier, ainsi que le menu principal
    """
    def transfo_tuple(mot: tuple[str],nombre_valeur:int)->tuple[str]:
        """
        prend en argument un tuple et le nombre n de chiffres que l'on veut récupérer
        renvoie un tuple contenant uniquement les n premiers chiffres du tuple d'entrée
        """
        valide = []
        for element in mot:
            if len(valide)==nombre_valeur:
                continue
            if element in chiffres and element!="0":
                valide.append(element)
        return tuple(valide)

    def verification(grille1: list, numero: int, coord_num: tuple) -> bool:
        """
        prend en argument la grille de jeu, les coordonnées d'une case ainsi que la valeur que l'on veut mettre dans la case
        vérifie s'il n'y a pas la même valeur dans la même ligne, la même colonne ou la même zone
        renvoie un booléen, True si on peut mettre la valeur dans la case, False sinon
        """
        num_ligne = int(coord_num[0])
        num_colonne = int(coord_num[1])
        num_zoneverif = ((num_ligne - 1) // 3) * 3 + (num_colonne - 1) // 3 + 1
        # création des listes des valeurs dans la ligne, la colonne et la zone
        ligneverif = grille1[num_ligne - 1]
        colonneverif = [grille1[k][num_colonne - 1] for k in range(9)]
        zoneverif = [grille1[ligne1 - 1][colonne1 - 1]
                     for ligne1 in range(((num_zoneverif - 1) // 3) * 3 + 1, ((num_zoneverif - 1) // 3) * 3 + 4)
                     for colonne1 in range(((num_zoneverif - 1) % 3) * 3 + 1, ((num_zoneverif - 1) % 3) * 3 + 4)]
        if numero in ligneverif or numero in colonneverif or numero in zoneverif: #vérification de l'appartenance
            return False
        return True

    def possibilites(grille3: list, coordonnees: tuple) -> list[int]:
        """
        prend en argument une grille et les coordonnées d'une case
        renvoie la liste des valeurs possibles à placer dans la case
        """
        possible = [i for i in range(1, 10)]
        impossible = []
        for element in possible:
            if not verification(grille3, element, coordonnees):
                impossible.append(element)
        for el in impossible:
            if el in possible:
                possible.remove(el)
        return possible

    def resolution(grille4: list[list[int]]) -> None:
        """
        recherche parmi les cases vides d'une grille si une case n'a qu'une seule valeur valide possible, dans ce cas, l'ajoute dans la grille
        """
        fini = False
        for lignes in range(9):
            for colonnes in range(9):
                if grille4[lignes][colonnes] == 0:
                    recherche = possibilites(grille4, (lignes + 1, colonnes + 1))
                    if len(recherche) == 1:
                        grille4[lignes][colonnes] = recherche[0]
                        fini = True
                        break
            if fini :
                break

    def resolution_ligne(grille5:list[list[int]],ligne:int,chiffre:int):
        """
        prend en argument une grille, un numéro de ligne et une valeur
        s'il y a une unique colonne où peut être placé le chiffre, la retourne
        retourne False sinon
        """
        L=[]
        for colonne in range(1,10):
            if grille5[ligne-1][colonne-1]==0: #recherche parmi les cases vides
                if verification(grille5,chiffre,(ligne,colonne)):
                    L.append(colonne)
        if len(L)==1:
            return L[0]
        else:
            return False

    def resolution_colonne(grille6:list[list[int]],colonne:int,chiffre:int):
        """
        prend en argument une grille, un numéro de colonne et une valeur
        s'il y a une unique ligne où peut être placé le chiffre, la retourne
        retourne False sinon
        """
        L=[]
        for ligne in range(1,10):
            if grille6[ligne-1][colonne-1]==0:#recherche parmi les cases vides
                if verification(grille6,chiffre,(ligne,colonne)):
                    L.append(ligne)
        if len(L)==1:
            return L[0]
        else :
            return False

    def resolution_zone(grille7: list[list[int]], zone: int, chiffre: int):
        """
        prend en argument une grille, un numéro de zone et une valeur
        s'il y a une unique position dans la zone où peut être placé le chiffre, la retourne
        retourne False sinon
        """
        L = []
        for ligne in range(((zone-1)//3)*3+1,((zone-1)//3)*3+4):
            for colonne in range(((zone-1)%3)*3+1,((zone-1)%3)*3+4):
                if grille7[ligne - 1][colonne - 1] == 0:
                    if  verification(grille7, chiffre, (ligne, colonne)):
                        L.append((ligne,colonne))
        if len(L) == 1 :
            return L[0]
        else:
            return False

    def creation() -> list[list[int]]:
        """
        crée une grille de sudoku incomplète en plaçant des valeurs valides aléatoires
        """
        grille8 = [[0 for i in range(9)] for j in range(9)]
        for i in range(25):
            bon = True
            dechetterie = []
            position = (randint(1, 9), randint(1, 9))  # génération d'une position aléatoire
            while grille8[position[0] - 1][position[1] - 1] != 0:
                position = (randint(1, 9), randint(1, 9))
            num_zone = ((position[0] - 1) // 3) * 3 + (position[1] - 1) // 3 + 1
            valeurs_possibles = possibilites(grille8, position).copy()  # valeurs possibles pour la position générée
            for el in valeurs_possibles:  # vérification que placer une certaine valeur possible à la position générée ne rend pas impossible la résolution de la grille
                rech_ligne1 = resolution_ligne(grille8, position[0], el)
                rech_colonne1 = resolution_colonne(grille8, position[1], el)
                rech_zone1 = resolution_zone(grille8, num_zone, el)
                if type(rech_ligne1) == int and rech_ligne1 != position[0]:
                    dechetterie.append(el)
                elif type(rech_colonne1) == int and rech_colonne1 != position[1]:
                    dechetterie.append(el)
                elif type(rech_zone1) == tuple and rech_zone1 != position:
                    dechetterie.append(el)
            for el in dechetterie:
                valeurs_possibles.remove(el)
            if len(valeurs_possibles) > 0:
                pos = randint(0, len(valeurs_possibles) - 1)
                grille8[position[0] - 1][position[1] - 1] = valeurs_possibles[pos]
            for l in range(9):  # vérification que la grille est toujours résoluble
                ligne = grille8[l].copy()
                colonne = [grille8[k][l] for k in range(9)]
                num_zon = l + 1
                zone = [grille8[ligne1 - 1][colonne1 - 1]
                        for ligne1 in range(((num_zon - 1) // 3) * 3 + 1, ((num_zon - 1) // 3) * 3 + 4)
                        for colonne1 in range(((num_zon - 1) % 3) * 3 + 1, ((num_zon - 1) % 3) * 3 + 4)]
                for c in range(9):
                    pol = possibilites(grille8, (l + 1, c + 1))
                    poc = possibilites(grille8, (c + 1, l + 1))
                    poz = possibilites(grille8, (
                    (((num_zon - 1) // 3) * 3) + 1 + (c // 3), (((num_zon - 1) % 3) * 3) + 1 + (c % 3)))
                    for el in pol:
                        if el not in ligne:
                            ligne.append(el)
                    ligne.sort()
                    while ligne[0] == 0:
                        ligne.pop(0)
                    for el in poc:
                        if el not in colonne:
                            colonne.append(el)
                    colonne.sort()
                    while colonne[0] == 0:
                        colonne.pop(0)
                    for el in poz:
                        if el not in zone:
                            zone.append(el)
                    zone.sort()
                    while zone[0] == 0:
                        zone.pop(0)
                if ligne != [1, 2, 3, 4, 5, 6, 7, 8, 9] or colonne != [1, 2, 3, 4, 5, 6, 7, 8, 9] or zone != [1, 2, 3,4, 5, 6, 7, 8, 9]:
                    bon = False
                    break
            for k in range(9): #teste si toutes les cases ont au moins un chiffre qui peut être placé dedans
                for j in range(9):
                    if grille8[k][j] == 0 and (not possibilites(grille8, (k, j))):
                        bon = False
                        break
                if not bon:
                    break
            if not bon:
                grille8[position[0] - 1][position[1] - 1] = 0
            res = []
            while res != grille8: #remplit les cases ayant une unique possibilité
                res = deepcopy(grille8)
                resolution(grille8)
                for groupe in range(1, 10):
                    for val in range(1, 10):
                        rech_ligne = resolution_ligne(grille8, groupe, val)
                        if type(rech_ligne) == int:
                            grille8[groupe - 1][rech_ligne - 1] = val
                        rech_colonne = resolution_colonne(grille8, groupe, val)
                        if type(rech_colonne) == int:
                            grille8[rech_colonne - 1][groupe - 1] = val
                        rech_zone = resolution_zone(grille8, groupe, val)
                        if type(rech_zone) == tuple:
                            grille8[rech_zone[0] - 1][rech_zone[1] - 1] = val
        return grille8

    def conversion(texte,position:int)->list[list[int]]:
        """
        prend en argument la grille de la sauvegarde en type str et la convertit en matrice
        """
        s = 0
        grille_str = list(texte.readlines()[position])
        for i in range(len(grille_str)): #suppression des caractères non voulus et conversion des chiffres en int
            if grille_str[i - s] == ' ' or grille_str[i - s] == ',' or grille_str[i - s] == '[' or grille_str[i - s] == ']':
                grille_str.pop(i - s)
                s += 1
            elif grille_str[i - s] in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']:
                grille_str[i - s] = int(grille_str[i - s])
        grille_matrice = []
        for i in range(9):#conversion d'une liste de 81 int en une matrice 9×9
            L = [].copy()
            for j in range(9):
                L.append(grille_str[9 * i + j])
            grille_matrice.append(L.copy())
        return grille_matrice

    def fin(grille5:list) -> bool:
        """
        prend une grille et vérifie si elle est complète
        """
        for i in range(9):
            for j in range(9):
                if grille5[i][j] == 0:
                    return False
        return True

    def backtracking(grille, coord):
        """
        prend en argument une grille incomplète
        remplit la grille de manière valide
        """
        global fini
        fini = False
        if fin(grille):
            fini = True
        if not fini and grille[coord[0] - 1][coord[1] - 1] != 0: #si la case est non vide, on passe à la case d'après
            if coord[1] == 9:
                backtracking(grille, (coord[0] + 1, 1))
            else:
                backtracking(grille, (coord[0], coord[1] + 1))
        if not fini:
            choix = possibilites(grille, (coord[0], coord[1]))
            if choix and not fini:
                for el in choix: #chaque case est remplit en fonction des possiblités, si la case n'a aucune possibilité, le programme revient en arrière
                    if not fini:
                        grille[coord[0] - 1][coord[1] - 1] = el
                        if coord[1] == 9:
                            backtracking(grille, (coord[0] + 1, 1))
                        else:
                            backtracking(grille, (coord[0], coord[1] + 1))
                if not fini:
                    grille[coord[0] - 1][coord[1] - 1] = 0

    def backtracking_compteur(grille, coord, nombre_solution):
        """
        prend en argument une grille incomplète
        remplit la grille de manière valide jusqu'à trouver 2 solutions
        """
        if fin(grille):
            nombre_solution += 1
            if nombre_solution <= 1:
                grille[8][8] = 0
            return nombre_solution
        stop = 0
        if nombre_solution <= 1 and (coord[0] == 10 or grille[coord[0] - 1][coord[1] - 1] != 0): #si la case est non vide, on passe à la case d'après
            if coord[0] == 10: #quand la fonction dépasse la dernière case (après avoir trouvé une solution), revient à la dernière case
                coord = (9, 9)
            if coord[1] == 9:
                nombre_solution = backtracking_compteur(grille, (coord[0] + 1, 1), nombre_solution)
                stop = 1
            else:
                nombre_solution = backtracking_compteur(grille, (coord[0], coord[1] + 1), nombre_solution)
                stop = 1
        if nombre_solution <= 1 and stop == 0:
            choix = possibilites(grille, (coord[0], coord[1]))
            if choix and nombre_solution <= 1:
                for el in choix: #chaque case est remplit en fonction des possiblités, si la case n'a aucune possibilité, le programme revient en arrière
                    if nombre_solution <= 1:
                        grille[coord[0] - 1][coord[1] - 1] = el
                        if coord[1] == 9:
                            nombre_solution = backtracking_compteur(grille, (coord[0] + 1, 1), nombre_solution)
                        else:
                            nombre_solution = backtracking_compteur(grille, (coord[0], coord[1] + 1), nombre_solution)
                if nombre_solution <= 1:
                    grille[coord[0] - 1][coord[1] - 1] = 0
        return nombre_solution

    def jeu(sudoku:list[list[int]],charge:bool)->None:
        """
        prend en argument une grille
        contient toutes les intéractions avec le joueur
        """
        abandon=False
        grille_jeu = deepcopy(sudoku)
        if charge:
            grille_originelle=deepcopy(nouv_grille_jeu_base)
        else:
            grille_originelle=deepcopy(grille_jeu)
        grille_depart = [[0 for i in range(9)] for j in range(9)]
        for i in range(9):
            for j in range(9):
                if grille_originelle[i][j] != 0:
                    grille_depart[i][j] = 1

        def modification(grille2: list, numero: int, coord_num: tuple) -> bool:
            """
            prend en argument la grille de jeu, les coordonnées d'une case ainsi que la valeur que l'on veut mettre dans la case
            vérifie que l'on peut modifier la valeur dans la case par la nouvelle donc s'il n'y a pas la même valeur dans la même ligne, la même colonne ou la même zone
            renvoie un booléen, True si on peut mettre la valeur dans la case, False sinon
            """
            if grille_depart[int(coord_num[0]) - 1][int(coord_num[1]) - 1] == 1:
                print("les nombres de départ ne sont pas modifiables")
                return False
            if grille2[int(coord_num[0]) - 1][int(coord_num[1]) - 1] == numero:
                print("c'est le même chiffre")
                return False
            return verification(grille2, numero, coord_num)
        #menu des actions du jeu
        while not fin(grille_jeu):
            afficher_grille(grille_jeu)
            choix = input("que faire? choisir: entrer/modifier/supprimer/sauvegarder/résoudre/quitter")

            if choix == "entrer" or choix=="ent":
                coord = tuple(input("choisir une case: ligne colonne"))
                coord=transfo_tuple(coord,2)
                while len(coord)!=2:
                    print("coordonnées invalides")
                    coord = tuple(input("choisir une case: ligne colonne"))
                    coord = transfo_tuple(coord,2)
                if grille_depart[int(coord[0]) - 1][int(coord[1]) - 1]!=0:
                    choix2=input('La case est non vide, modifier la case?')
                    if choix2=="oui":
                        nombre = input("numéro à mettre dans la case:")
                        if nombre in chiffres :
                            if modification(grille_jeu, int(nombre), coord):
                                grille_jeu[int(coord[0]) - 1][int(coord[1]) - 1] = int(nombre)
                            else:
                                print("action impossible")
                        else:
                            print("valeur non valide")
                else:
                    nombre = input("numéro à mettre dans la case:")
                    if nombre in chiffres :
                        if verification(grille_jeu, int(nombre), coord):
                            grille_jeu[int(coord[0]) - 1][int(coord[1]) - 1] = int(nombre)
                            grille_depart[int(coord[0]) - 1][int(coord[1]) - 1] = 2
                        else:
                            print("action interdite")
                    else:
                        print("valeur non valide")

            elif choix == "modifier" or choix=="mod":
                coord = tuple(input("choisir la case à modifier: ligne colonne"))
                coord = transfo_tuple(coord,2)
                while len(coord) != 2:
                    print("coordonnées invalides")
                    coord = tuple(input("choisir une case: ligne colonne"))
                    coord = transfo_tuple(coord,2)
                nombre = input("numéro à mettre dans la case:")
                if nombre in chiffres:
                    if modification(grille_jeu, int(nombre), coord):
                        grille_jeu[int(coord[0]) - 1][int(coord[1]) - 1] = int(nombre)
                    else:
                        print("action impossible")
                else:
                    print("valeur non valide")

            elif choix == "supprimer" or choix=="sup":
                coord = tuple(input("choisir la case du nombre à supprimer:"))
                coord = transfo_tuple(coord,2)
                while len(coord) != 2:
                    print("coordonnées invalides")
                    coord = tuple(input("choisir une case: ligne colonne"))
                    coord = transfo_tuple(coord,2)
                if grille_depart[int(coord[0]) - 1][int(coord[1]) - 1] != 1:
                    grille_jeu[int(coord[0]) - 1][int(coord[1]) - 1] = 0
                else:
                    print("les nombres de départ ne sont pas supprimables")

            elif choix=="resoudre" or choix=="résoudre":
                afficher_grille(grille_fini)
                abandon = True
                break

            elif choix=="quitter" or choix=="quit":
                while True:
                    confirmation=input("Attention, si la partie n'a pas été sauvegardé, les progrès seront perdus, continuer?")
                    if confirmation=='oui':
                        return None
                    elif confirmation=='non':
                        break

            elif choix == "sauvegarder":#affichage des noms de sauvegarde
                if exists('sudoku_g12_sauvegarde1.txt'):
                    nom_sauvegarde1=open('sudoku_g12_sauvegarde1.txt','r').readlines()[1]
                else:
                    nom_sauvegarde1="1. emplacement vide"
                if exists('sudoku_g12_sauvegarde2.txt'):
                    nom_sauvegarde2=open('sudoku_g12_sauvegarde2.txt','r').readlines()[1]
                else:
                    nom_sauvegarde2="2. emplacement vide"
                if exists('sudoku_g12_sauvegarde3.txt'):
                    nom_sauvegarde3=open('sudoku_g12_sauvegarde3.txt','r').readlines()[1]
                else:
                    nom_sauvegarde3="3. emplacement vide"
                if exists('sudoku_g12_sauvegarde4.txt'):
                    nom_sauvegarde4=open('sudoku_g12_sauvegarde4.txt','r').readlines()[1]
                else:
                    nom_sauvegarde4="4. emplacement vide"
                if exists('sudoku_g12_sauvegarde5.txt'):
                    nom_sauvegarde5=open('sudoku_g12_sauvegarde5.txt','r').readlines()[1]
                else:
                    nom_sauvegarde5="5. emplacement vide"
                print( nom_sauvegarde1, "\n", nom_sauvegarde2, "\n",nom_sauvegarde3, "\n", nom_sauvegarde4, "\n", nom_sauvegarde5)
                save = input("choisir un emplacement de sauvegarde (entre 1 et 5)")
                while save!="1" and save!="2" and save!="3" and save!="4" and save!="5":
                    print("emplacement invalide")
                    save = input("choisir un emplacement de sauvegarde (entre 1 et 5)")
                nom=input("nom de la sauvegarde")
                while nom=="1. emplacement vide" or nom=="2. emplacement vide" or nom=="3. emplacement vide" or nom=="4. emplacement vide" or nom=="5. emplacement vide" or nom=="" :
                    print("nom de sauvegarde invalide")
                    nom = input("nom de la sauvegarde")
                is_save_true = False
                while True: #sauvegarde la grille sur un fichier texte externe
                    if save == '1':
                        sauvegarde1=open('sudoku_g12_sauvegarde1.txt','w')
                        sauvegarde1.write("fichier de sauvegarde 1, veuillez ne pas modifier ce fichier\n"+ '1.' + nom +'\n'+ str(grille_jeu)+"\n"+str(grille_originelle))
                        sauvegarde1.close()
                        is_save_true = True
                        break
                    elif save == '2':
                        sauvegarde2 = open('sudoku_g12_sauvegarde2.txt', 'w')
                        sauvegarde2.write("fichier de sauvegarde 2, veuillez ne pas modifier ce fichier\n" + '2.' + nom +'\n'+ str(grille_jeu)+"\n"+str(grille_originelle))
                        sauvegarde2.close()
                        is_save_true = True
                        break
                    elif save == '3':
                        sauvegarde3 = open('sudoku_g12_sauvegarde3.txt', 'w')
                        sauvegarde3.write("fichier de sauvegarde 3, veuillez ne pas modifier ce fichier\n" + '3.' + nom +'\n'+ str(grille_jeu)+"\n"+str(grille_originelle))
                        sauvegarde3.close()
                        is_save_true = True
                        break
                    elif save == '4':
                        sauvegarde4 = open('sudoku_g12_sauvegarde4.txt', 'w')
                        sauvegarde4.write("fichier de sauvegarde 4, veuillez ne pas modifier ce fichier\n" + '4.' + nom +'\n'+ str(grille_jeu)+"\n"+str(grille_originelle))
                        sauvegarde4.close()
                        is_save_true = True
                        break
                    elif save == '5':
                        sauvegarde5 = open('sudoku_g12_sauvegarde5.txt', 'w')
                        sauvegarde5.write("fichier de sauvegarde 5, veuillez ne pas modifier ce fichier\n" + '5.' +nom +'\n'+ str(grille_jeu)+"\n"+str(grille_originelle))
                        sauvegarde5.close()
                        is_save_true = True
                        break
                    elif save== 'retour':
                        break
                if is_save_true :
                    print("partie sauvegardé")
                    while True :
                        quitte=input("retour au menu ?")
                        if quitte=="oui":
                            return None
                        elif quitte=='non':
                            break
        if not abandon:
            print("Bravo! Vous avez gagné!")
    #menu principal du jeu
    while True:
        print("SUDOKU\n menu")
        debut=input("nouvelle partie\n charger partie \n quitter")

        if debut=="nouvelle partie" or debut=="nouvelle":
            facteur_dif=75
            retour=False
            while True:
                difficulte=input("choisir la difficulté:\n facile \n normal \n difficile")
                if difficulte=="facile" or difficulte=="easy":
                    facteur_dif=50
                    break
                elif difficulte=="normal":
                    facteur_dif=75
                    break
                elif difficulte=="difficile" or difficulte=="hard":
                    facteur_dif=100
                    break
                elif difficulte=="retour" or difficulte=="return":
                    retour=True
                    break
                else:
                    print("choix invalide")
            if not retour:
                supppression = [(randint(0, 8), randint(0, 8)) for a in range(facteur_dif)]
                etat_prec = creation()
                backtracking(etat_prec, (1, 1))
                grille_fini=deepcopy(etat_prec)
                for element in supppression:
                    nouv_etat = deepcopy(etat_prec)
                    nouv_etat[element[0]][element[1]] = 0
                    if backtracking_compteur(nouv_etat, (1, 1), 0) == 1:
                        etat_prec = deepcopy(nouv_etat)
                jeu(etat_prec,False)

        elif debut=="charger partie" or debut=="charger":
            while True: #importation des noms des sauvegardes
                if exists('sudoku_g12_sauvegarde1.txt'):
                    nom_charge1=open('sudoku_g12_sauvegarde1.txt','r').readlines()[1]
                else:
                    nom_charge1="1. emplacement vide"
                if exists('sudoku_g12_sauvegarde2.txt'):
                    nom_charge2=open('sudoku_g12_sauvegarde2.txt','r').readlines()[1]
                else:
                    nom_charge2="2. emplacement vide"
                if exists('sudoku_g12_sauvegarde3.txt'):
                    nom_charge3=open('sudoku_g12_sauvegarde3.txt','r').readlines()[1]
                else:
                    nom_charge3="3. emplacement vide"
                if exists('sudoku_g12_sauvegarde4.txt'):
                    nom_charge4=open('sudoku_g12_sauvegarde4.txt','r').readlines()[1]
                else:
                    nom_charge4="4. emplacement vide"
                if exists('sudoku_g12_sauvegarde5.txt'):
                    nom_charge5=open('sudoku_g12_sauvegarde5.txt','r').readlines()[1]
                else:
                    nom_charge5="5. emplacement vide"
                print( nom_charge1, "\n", nom_charge2, "\n",nom_charge3, "\n", nom_charge4, "\n", nom_charge5)
                charge = input("choisir la partie à reprendre(entre 1 et 5)")
                if charge == '1' and nom_charge1 != "1. emplacement vide":
                    sauvegarde1=open('sudoku_g12_sauvegarde1.txt','r')
                    nouv_grille_jeu=conversion(sauvegarde1,2)
                    sauvegarde1.close()
                    sauvegarde1 = open('sudoku_g12_sauvegarde1.txt', 'r')
                    nouv_grille_jeu_base = conversion(sauvegarde1, 3)
                    sauvegarde1.close()
                    jeu(nouv_grille_jeu,True)
                    break
                elif charge == '2' and nom_charge2 != "2. emplacement vide":
                    sauvegarde2 = open('sudoku_g12_sauvegarde2.txt', 'r')
                    nouv_grille_jeu = conversion(sauvegarde2,2)
                    sauvegarde2.close()
                    sauvegarde2 = open('sudoku_g12_sauvegarde2.txt', 'r')
                    nouv_grille_jeu_base = conversion(sauvegarde2, 3)
                    sauvegarde2.close()
                    jeu(nouv_grille_jeu,True)
                    break
                elif charge == '3' and nom_charge3 != "3. emplacement vide":
                    sauvegarde3 = open('sudoku_g12_sauvegarde3.txt', 'r')
                    nouv_grille_jeu = conversion(sauvegarde3,2)
                    sauvegarde3.close()
                    sauvegarde3 = open('sudoku_g12_sauvegarde3.txt', 'r')
                    nouv_grille_jeu_base = conversion(sauvegarde3, 3)
                    sauvegarde3.close()
                    jeu(nouv_grille_jeu,True)
                    break
                elif charge == '4' and nom_charge4 != "4. emplacement vide":
                    sauvegarde4 = open('sudoku_g12_sauvegarde4.txt', 'r')
                    nouv_grille_jeu = conversion(sauvegarde4,2)
                    sauvegarde4.close()
                    sauvegarde4 = open('sudoku_g12_sauvegarde4.txt', 'r')
                    nouv_grille_jeu_base = conversion(sauvegarde4, 3)
                    sauvegarde4.close()
                    jeu(nouv_grille_jeu,True)
                    break
                elif charge == '5' and nom_charge5 != "5. emplacement vide":
                    sauvegarde5 = open('sudoku_g12_sauvegarde5.txt', 'r')
                    nouv_grille_jeu = conversion(sauvegarde5,2)
                    sauvegarde5.close()
                    sauvegarde5 = open('sudoku_g12_sauvegarde5.txt', 'r')
                    nouv_grille_jeu_base=conversion(sauvegarde5, 3)
                    sauvegarde5.close()
                    jeu(nouv_grille_jeu,True)
                    break
                elif charge=="retour":
                    break
                else:
                    print("emplacement de sauvegarde non valide")

        elif debut=="quitter" or debut=="quit":
            break
jeu_complet()