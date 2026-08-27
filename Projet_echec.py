import copy
from random import randint

# définition des variables constantes
bpion = {"type": "pion", "couleur": "blanc"}
npion = {"type": "pion", "couleur": "noir"}
broi = {"type": "Roi", "couleur": "blanc"}
nroi = {"type": "Roi", "couleur": "noir"}
breine = {"type": "reine", "couleur": "blanc"}
nreine = {"type": "reine", "couleur": "noir"}
bfou = {"type": "fou", "couleur": "blanc"}
nfou = {"type": "fou", "couleur": "noir"}
btour = {"type": "tour", "couleur": "blanc"}
ntour = {"type": "tour", "couleur": "noir"}
bcavalier = {"type": "cavalier", "couleur": "blanc"}
ncavalier = {"type": "cavalier", "couleur": "noir"}

materiel = {"pion": 100, "reine": 900, "fou": 330, "cavalier": 320, "tour": 500, "Roi": 20000}

b_pion_eval = [[0, 0, 0, 0, 0, 0, 0, 0],
               [50, 50, 50, 50, 50, 50, 50, 50],
               [10, 10, 20, 30, 30, 20, 10, 10],
               [5, 5, 10, 25, 25, 10, 5, 5],
               [0, 0, 0, 20, 20, 0, 0, 0],
               [5, -5, -10, 0, 0, -10, -5, 5],
               [5, 10, 10, -20, -20, 10, 10, 5],
               [0, 0, 0, 0, 0, 0, 0, 0]]

b_cavalier_eval = [[-50, -40, -30, -30, -30, -30, -40, -50],
                   [-40, -20, 0, 0, 0, 0, -20, -40],
                   [-30, 0, 10, 15, 15, 10, 0, -30],
                   [-30, 5, 15, 20, 20, 15, 5, -30],
                   [-30, 0, 15, 20, 20, 15, 0, -30],
                   [-30, 5, 10, 15, 15, 10, 5, -30],
                   [-40, -20, 0, 5, 5, 0, -20, -40],
                   [-50, -40, -30, -30, -30, -30, -40, -50]]

b_fou_eval = [[-20, -10, -10, -10, -10, -10, -10, -20],
              [-10, 0, 0, 0, 0, 0, 0, -10],
              [-10, 0, 5, 10, 10, 5, 0, -10],
              [-10, 5, 5, 10, 10, 5, 5, -10],
              [-10, 0, 10, 10, 10, 10, 0, -10],
              [-10, 10, 10, 10, 10, 10, 10, -10],
              [-10, 5, 0, 0, 0, 0, 5, -10],
              [-20, -10, -10, -10, -10, -10, -10, -20]]

b_tour_eval = [[-20, -10, -10, -10, -10, -10, -10, -20],
               [-10, 0, 0, 0, 0, 0, 0, -10],
               [-10, 0, 5, 10, 10, 5, 0, -10],
               [-10, 5, 5, 10, 10, 5, 5, -10],
               [-10, 0, 10, 10, 10, 10, 0, -10],
               [-10, 10, 10, 10, 10, 10, 10, -10],
               [-10, 5, 0, 0, 0, 0, 5, -10],
               [-20, -10, -10, -10, -10, -10, -10, -20]]

b_reine_eval = [[-20, -10, -10, -5, -5, -10, -10, -20],
                [-10, 0, 0, 0, 0, 0, 0, -10],
                [-10, 0, 5, 5, 5, 5, 0, -10],
                [-5, 0, 5, 5, 5, 5, 0, -5],
                [0, 0, 5, 5, 5, 5, 0, -5],
                [-10, 5, 5, 5, 5, 5, 0, -10],
                [-10, 0, 5, 0, 0, 0, 0, -10],
                [-20, -10, -10, -5, -5, -10, -10, -20]]

b_roi_eval_middle_game = [[-30, -40, -40, -50, -50, -40, -40, -30],
                          [-30, -40, -40, -50, -50, -40, -40, -30],
                          [-30, -40, -40, -50, -50, -40, -40, -30],
                          [-30, -40, -40, -50, -50, -40, -40, -30],
                          [-20, -30, -30, -40, -40, -30, -30, -20],
                          [-10, -20, -20, -20, -20, -20, -20, -10],
                          [20, 20, 0, 0, 0, 0, 20, 20],
                          [20, 30, 10, 0, 0, 10, 30, 20]]

b_roi_eval_end_game = [[-50, -40, -30, -20, -20, -30, -40, -50],
                       [-30, -20, -10, 0, 0, -10, -20, -30],
                       [-30, -10, 20, 30, 30, 20, -10, -30],
                       [-30, -10, 30, 40, 40, 30, -10, -30],
                       [-30, -10, 30, 40, 40, 30, -10, -30],
                       [-30, -10, 20, 30, 30, 20, -10, -30],
                       [-30, -30, 0, 0, 0, 0, -30, -30],
                       [-50, -30, -30, -30, -30, -30, -30, -50]]

echiquier_base = [[ntour, ncavalier, nfou, nreine, nroi, nfou, ncavalier, ntour],
                  [npion for i in range(8)],
                  [{} for i in range(8)],
                  [{} for i in range(8)],
                  [{} for i in range(8)],
                  [{} for i in range(8)],
                  [bpion for i in range(8)],
                  [btour, bcavalier, bfou, breine, broi, bfou, bcavalier, btour]]


def afficher_echiquier(echiquier: list[list[dict]]) -> None:
    """
    Affiche l'échiquier "proprement"
    """
    res = '  ' + 27 * '—' + '\n'
    compteur = 8
    for ligne in echiquier:
        chaine = ""
        j = 0
        while j < len(ligne):
            case = ligne[j]
            if case == {}:
                chaine = chaine + '   '
                j += 1
            else:
                chaine = chaine + case["couleur"][0] + case["type"][0] + ' '
                j += 1
        chaine = str(compteur) + ' | ' + chaine + '|\n'
        compteur -= 1
        res += chaine
    res += '  ' + 27 * '—' + '\n'
    res += '    a  b  c  d   e  f  g  h  '
    print(res)


def conversion(coordonnees: str) -> tuple[int, int]:
    """
    convertit les coordonnées de l'échiquier en coordonnées d'une matrice
    """
    x, y = coordonnees[0], coordonnees[1]
    return 8 - int(y), (ord(x) - ord("a"))


# fonctions de déplacement

def deplacement_tour(echiquier: list[list[dict]], position: tuple[int, int], joueur: str) -> set[tuple[int, int]]:
    """
    renvoie les positions atteignables par la tour
    """
    pos = set()
    haut, bas, gauche, droite = (True, True, True, True)
    for i in range(1, 8):
        if position[1] + i < 8 and droite:
            if echiquier[position[0]][position[1] + i] == {}:
                pos.add((position[0], position[1] + i))
            elif echiquier[position[0]][position[1] + i]["couleur"] == joueur:
                droite = False
            else:
                pos.add((position[0], position[1] + i))
                droite = False
        if position[1] - i > -1 and gauche:
            if echiquier[position[0]][position[1] - i] == {}:
                pos.add((position[0], position[1] - i))
            elif echiquier[position[0]][position[1] - i]["couleur"] == joueur:
                gauche = False
            else:
                pos.add((position[0], position[1] - i))
                gauche = False
        if position[0] + i < 8 and bas:
            if echiquier[position[0] + i][position[1]] == {}:
                pos.add((position[0] + i, position[1]))
            elif echiquier[position[0] + i][position[1]]["couleur"] == joueur:
                bas = False
            else:
                pos.add((position[0] + i, position[1]))
                bas = False
        if position[0] - i > -1 and haut:
            if echiquier[position[0] - i][position[1]] == {}:
                pos.add((position[0] - i, position[1]))
            elif echiquier[position[0] - i][position[1]]["couleur"] == joueur:
                haut = False
            else:
                pos.add((position[0] - i, position[1]))
                haut = False
    return pos


def deplacement_fou(echiquier: list[list[dict]], position: tuple[int, int], joueur: str) -> set[tuple[int, int]]:
    """
    renvoie les positions atteignables par le fou
    """
    pos = set()
    hd, hg, bd, bg = (True, True, True, True)
    for i in range(1, 8):
        if position[0] + i < 8 and position[1] + i < 8 and bd:
            if echiquier[position[0] + i][position[1] + i] == {}:
                pos.add((position[0] + i, position[1] + i))
            elif echiquier[position[0] + i][position[1] + i]["couleur"] == joueur:
                bd = False
            else:
                pos.add((position[0] + i, position[1] + i))
                bd = False
        if position[0] - i > -1 and position[1] + i < 8 and hd:
            if echiquier[position[0] - i][position[1] + i] == {}:
                pos.add((position[0] - i, position[1] + i))
            elif echiquier[position[0] - i][position[1] + i]["couleur"] == joueur:
                hd = False
            else:
                pos.add((position[0] - i, position[1] + i))
                hd = False
        if position[0] + i < 8 and position[1] - i > -1 and bg:
            if echiquier[position[0] + i][position[1] - i] == {}:
                pos.add((position[0] + i, position[1] - i))
            elif echiquier[position[0] + i][position[1] - i]["couleur"] == joueur:
                bg = False
            else:
                pos.add((position[0] + i, position[1] - i))
                bg = False
        if position[0] - i > -1 and position[1] - i > -1 and hg:
            if echiquier[position[0] - i][position[1] - i] == {}:
                pos.add((position[0] - i, position[1] - i))
            elif echiquier[position[0] - i][position[1] - i]["couleur"] == joueur:
                hg = False
            else:
                pos.add((position[0] - i, position[1] - i))
                hg = False
    return pos


def deplacement_reine(echiquier: list[list[dict]], position: tuple[int, int], joueur: str) -> set[tuple[int, int]]:
    """
    renvoie les positions atteignables par la reine
    """
    return deplacement_tour(echiquier, position, joueur) | deplacement_fou(echiquier, position, joueur)


def deplacement_cavalier(echiquier: list[list[dict]], position: tuple[int, int], joueur: str) -> set[tuple[int, int]]:
    """
    renvoie les positions atteignables par le cavalier
    """
    pos = set()
    for vert in range(-2, 3):
        if vert != 0:
            for i in range(2):
                hori = (3 - abs(vert)) * ((-1) ** i)
                if -1 < position[0] + vert < 8 and -1 < position[1] + hori < 8:
                    if echiquier[position[0] + vert][position[1] + hori] == {} or \
                            echiquier[position[0] + vert][position[1] + hori]["couleur"] != joueur:
                        pos.add((position[0] + vert, position[1] + hori))
    return pos


def deplacement_roi(echiquier: list[list[dict]], position: tuple[int, int], joueur: str, proque: bool, groque: bool) -> \
set[tuple[int, int]]:
    """
    renvoie les positions atteignables par le roi
    """
    pos = set()
    for vert in range(-1, 2):
        for hori in range(-1, 2):
            if abs(vert) + abs(hori) != 0:
                if -1 < position[0] + vert < 8 and -1 < position[1] + hori < 8:
                    if echiquier[position[0] + vert][position[1] + hori] == {} or \
                            echiquier[position[0] + vert][position[1] + hori]["couleur"] != joueur:
                        pos.add((position[0] + vert, position[1] + hori))
    if proque:
        if joueur == "blanc":
            pos.add((7, 6))
        else:
            pos.add((0, 6))
    if groque:
        if joueur == "blanc":
            pos.add((7, 2))
        else:
            pos.add((0, 2))
    return pos


def deplacement_bpion(echiquier: list[list[dict]], position: tuple[int, int], joueur: str,
                      prec: tuple[tuple[int, int], tuple[int, int], str]) -> tuple[set[tuple[int, int]], bool]:
    """
    renvoie les positions atteignables par le pion blanc
    """
    pos = set()
    en_passant = False
    if echiquier[position[0] - 1][position[1]] == {}:
        pos.add((position[0] - 1, position[1]))
        if position[0] == 6 and echiquier[position[0] - 2][position[1]] == {}:
            pos.add((position[0] - 2, position[1]))
    if position[1] > 0:
        if echiquier[position[0] - 1][position[1] - 1] != {} and echiquier[position[0] - 1][position[1] - 1][
            "couleur"] != joueur:
            pos.add((position[0] - 1, position[1] - 1))
        elif position[0] == 3 and echiquier[position[0]][position[1] - 1] == npion and prec[0] == (
        1, position[1] - 1) and prec[2] == "pion":
            pos.add((position[0] - 1, position[1] - 1))
            en_passant = True
    if position[1] < 7:
        if echiquier[position[0] - 1][position[1] + 1] != {} and echiquier[position[0] - 1][position[1] + 1][
            "couleur"] != joueur:
            pos.add((position[0] - 1, position[1] + 1))
        elif position[0] == 3 and echiquier[position[0]][position[1] + 1] == npion and prec[0] == (
        1, position[1] + 1) and prec[2] == "pion":
            pos.add((position[0] - 1, position[1] + 1))
            en_passant = True
    return pos, en_passant


def deplacement_npion(echiquier: list[list[dict]], position: tuple[int, int], joueur: str,
                      prec: tuple[tuple[int, int], tuple[int, int], str]) -> tuple[set[tuple[int, int]], bool]:
    """
    renvoie les positions atteignables par le pion noir
    """
    pos = set()
    en_passant = False
    if echiquier[position[0] + 1][position[1]] == {}:
        pos.add((position[0] + 1, position[1]))
        if position[0] == 1 and echiquier[position[0] + 2][position[1]] == {}:
            pos.add((position[0] + 2, position[1]))
    if position[1] > 0:
        if echiquier[position[0] + 1][position[1] - 1] != {} and echiquier[position[0] + 1][position[1] - 1][
            "couleur"] != joueur:
            pos.add((position[0] + 1, position[1] - 1))
        elif position[0] == 4 and echiquier[position[0]][position[1] - 1] == bpion and prec[0] == (
        6, position[1] - 1) and prec[2] == "pion":
            pos.add((position[0] + 1, position[1] - 1))
            en_passant = True
    if position[1] < 7:
        if echiquier[position[0] + 1][position[1] + 1] != {} and echiquier[position[0] + 1][position[1] + 1][
            "couleur"] != joueur:
            pos.add((position[0] + 1, position[1] + 1))
        elif position[0] == 4 and echiquier[position[0]][position[1] - 1] == bpion and prec[0] == (
        6, position[1] - 1) and prec[2] == "pion":
            pos.add((position[0] + 1, position[1] - 1))
            en_passant = True
    return pos, en_passant


def promotion(echiquier: list[list[dict]], position: tuple[int, int], joueur: str) -> None:
    """
    demande au joueur son choix pour la promotion du pion
    """
    while True:
        promo = input("Promotion du pion; choisir la nouvelle pièce:")
        if joueur == "blanc":
            if promo == "c" or promo == "cavalier":
                echiquier[position[0]][position[1]] = bcavalier
                break
            elif promo == "f" or promo == "fou":
                echiquier[position[0]][position[1]] = bfou
                break
            elif promo == "t" or promo == "tour":
                echiquier[position[0]][position[1]] = btour
                break
            elif promo == "r" or promo == "reine":
                echiquier[position[0]][position[1]] = breine
                break
        else:
            if promo == "c" or promo == "cavalier":
                echiquier[position[0]][position[1]] = ncavalier
                break
            elif promo == "f" or promo == "fou":
                echiquier[position[0]][position[1]] = nfou
                break
            elif promo == "t" or promo == "tour":
                echiquier[position[0]][position[1]] = ntour
                break
            elif promo == "r" or promo == "reine":
                echiquier[position[0]][position[1]] = nreine
                break


# évaluation de la position

def evaluate(board: list[list[dict]]) -> float:
    score = 0
    score += evaluation_piece(board)
    return score


def evaluation_piece(board: list[list[dict]]) -> float:
    res = 0
    for i in range(8):
        for j in range(8):
            if board[i][j] != {}:

                if board[i][j]["type"] == "pion":
                    if board[i][j]["couleur"] == "blanc":
                        res += 100 + b_pion_eval[i][j]
                    else:
                        res -= 100 + b_pion_eval[7 - i][7 - j]

                if board[i][j]["type"] == "cavalier":
                    if board[i][j]["couleur"] == "blanc":
                        res += 320 + b_cavalier_eval[i][j]

                    else:
                        res -= 320 + b_cavalier_eval[7 - i][7 - j]

                if board[i][j]["type"] == "fou":
                    if board[i][j]["couleur"] == "blanc":
                        res += 330 + b_fou_eval[i][j]
                    else:
                        res -= 330 + b_fou_eval[7 - i][7 - j]

                if board[i][j]["type"] == "tour":
                    if board[i][j]["couleur"] == "blanc":
                        res += 500 + b_tour_eval[i][j]
                    else:
                        res -= 500 + b_tour_eval[7 - i][7 - j]

                if board[i][j]["type"] == "reine":
                    if board[i][j]["couleur"] == "blanc":
                        res += 900 + b_reine_eval[i][j]
                    else:
                        res -= 900 + b_reine_eval[7 - i][7 - j]

                if board[i][j]["type"] == "Roi":
                    if board[i][j]["couleur"] == "blanc":
                        res += 20000 + b_roi_eval_middle_game[i][j]
                    else:
                        res -= 20000 + b_roi_eval_middle_game[7 - i][7 - j]
    return res


def securite_roi(board: list[list[dict]]) -> float:
    res = 0
    return res


def evaluation_pion(board: list[list[dict]]) -> float:
    res = 0
    return res


def coups_possibles(board: list[list[dict]], joueur: str) -> list[tuple[tuple[int, int], tuple[int, int], str]]:
    """
    Évalue tous les coups possibles pour un joueur et les renvoie sous forme de liste
    contenant des tuples : (position de départ, position d'arrivée, type de pièce)
    """
    liste_coups = []
    for i in range(8):  # Parcours des pièces de l'échiquier du joueur
        for j in range(8):
            piece = board[i][j]
            if piece != {} and piece["couleur"] == joueur:
                type_piece = piece["type"]
                pos_depart = (i, j)

                # Récupération des destinations selon le type de pièce
                if type_piece == "tour":
                    destinations = deplacement_tour(board, pos_depart, joueur)
                elif type_piece == "fou":
                    destinations = deplacement_fou(board, pos_depart, joueur)
                elif type_piece == "reine":
                    destinations = deplacement_reine(board, pos_depart, joueur)
                elif type_piece == "cavalier":
                    destinations = deplacement_cavalier(board, pos_depart, joueur)
                elif type_piece == "Roi":
                    destinations = deplacement_roi(board, pos_depart, joueur, False, False)
                elif type_piece == "pion":
                    if joueur == "blanc":
                        destinations, _ = deplacement_bpion(board, pos_depart, joueur, ((-1, -1), (-1, -1), ""))
                    else:
                        destinations, _ = deplacement_npion(board, pos_depart, joueur, ((-1, -1), (-1, -1), ""))

                # Ajout de chaque coup possible à la liste
                for pos_arrivee in destinations:
                    liste_coups.append((pos_depart, pos_arrivee, type_piece))

    return liste_coups


def simuler_coup(board: list[list[dict]], coup: tuple[tuple[int, int], tuple[int, int], str]) -> list[list[dict]]:
    """
    Simule un coup sur une copie du plateau et renvoie le nouveau plateau
    """
    (x_dep, y_dep), (x_arr, y_arr), type_piece = coup

    # Creation d'un nouveau plateau pour laisser l'original inchangé
    nouveau_plateau = copy.deepcopy(board)

    # Récupération de la pièce jouée
    piece = nouveau_plateau[x_dep][y_dep]

    # Modification des cases
    nouveau_plateau[x_dep][y_dep] = {}
    nouveau_plateau[x_arr][y_arr] = piece
    if piece["type"] == "pion":
        if piece["couleur"] == "blanc" and x_arr == 0:
            nouveau_plateau[x_arr][y_arr] = {"type": "reine", "couleur": "blanc"}
        elif piece["couleur"] == "noir" and x_arr == 7:
            nouveau_plateau[x_arr][y_arr] = {"type": "reine", "couleur": "noir"}

    return nouveau_plateau


def roi_est_en_echec(board: list[list[dict]], joueur: str) -> bool:
    """
    Renvoie True si le roi du joueur est en échec dans le plateau actuel
    """
    # Trouver la position du roi
    pos_roi = None
    for i in range(8):
        for j in range(8):
            piece = board[i][j]
            if piece != {} and piece["type"] == "Roi" and piece["couleur"] == joueur:
                pos_roi = (i, j)
                break
        if pos_roi:
            break
    if pos_roi is None:
        return True  # roi absent → illégal

    # Vérifie si une pièce adverse peut capturer le roi
    adversaire = "noir" if joueur == "blanc" else "blanc"
    coups_adverses = coups_possibles(board, adversaire)
    for _, arrivee, _ in coups_adverses:
        if arrivee == pos_roi:
            return True
    return False


def minimax(board: list[list[dict]], profondeur: int, couleur_joueur: str, maximisant: bool) -> tuple[None, float] | \
                                                                                                tuple[tuple[tuple[
                                                                                                    int, int], tuple[
                                                                                                    int, int], str] | None, float]:
    """
    Fonction qui, à partir d’un plateau, d’une profondeur, de la couleur du joueur courant et d’un indicateur maximisant/minimisant, renvoie le meilleur
    coup et son score évalué du point de vue du joueur actuel, avec un score plus élevé favorable au joueur maximisant et un score plus faible favorable au
    joueur minimisant
    """
    #  Cas de base donne la valeur du plateau de telle sorte que, plus elle est grande mieux le plateau est pour le maximisant
    if profondeur == 0:
        score = evaluate(board)
        perspective = ((couleur_joueur == "blanc") == maximisant)
        if perspective:
            score_ajuste = score
        else:
            score_ajuste = -score
        return None, score_ajuste

    # Génération des coups possibles pour le joueur courant
    coups = coups_possibles(board, couleur_joueur)

    # Cas aucun coup possible
    if not coups:
        score = evaluate(board)
        perspective = ((couleur_joueur == "blanc") == maximisant)
        if perspective:
            score_ajuste = score
        else:
            score_ajuste = -score
        return None, score_ajuste

    # Initialisation
    meilleur_coup = None
    if maximisant:
        meilleur_score = -float('inf')
    else:
        meilleur_score = float('inf')

    # Parcours de tous les coups possibles
    eval=evaluate(board)
    score=-float('inf')
    c=0
    for coup in coups:
        c+=1
        nouveau_plateau = simuler_coup(board, coup)
        nouv_eval=evaluate(nouveau_plateau)
        # Rejeter les coups illégaux qui laissent le roi en échec
        if roi_est_en_echec(nouveau_plateau, couleur_joueur):
            continue
        if couleur_joueur == "blanc":
            couleur_adverse = "noir"
        else:
            couleur_adverse = "blanc"

        # Appel récursif (inversion couleur et rôle)
        if (maximisant and nouv_eval>=eval) or ((not maximisant )and nouv_eval<=eval):
            _, score = minimax(nouveau_plateau, profondeur - 1, couleur_adverse, not maximisant)
        else:
            continue
        # Mise à jour du meilleur coup
        if (maximisant and score > meilleur_score) or (not maximisant and score < meilleur_score):
            meilleur_score = score
            meilleur_coup = coup
    print(c)
    return meilleur_coup, meilleur_score


def jeu_complet():
    def jeu(echiquier: list[list[dict]], bot:str) -> None:
        # définition des variables
        couleurs = ["noir", "blanc"]
        joueur = "blanc"
        nproque, ngroque, bproque, bgroque = (True, True, True, True)
        prec = None
        compo = {"bRoi": 1, "breine": 1, "btour": 2, "bfou": 2, "bcavalier": 2, "bpion": 8, "nRoi": 1, "nreine": 1,
                 "ntour": 2, "nfou": 2, "ncavalier": 2, "npion": 8}
        while True:
            # analyse de début de tour
            nproquet, ngroquet, bproquet, bgroquet = (True, True, True, True)
            if joueur == "blanc":
                if echiquier[7][5] != {} or echiquier[7][6] != {}:
                    bproquet = False
                if echiquier[7][1] != {} or echiquier[7][2] != {} or echiquier[7][3] != {}:
                    bgroquet = False
            else:
                if echiquier[0][5] != {} or echiquier[0][6] != {}:
                    nproquet = False
                if echiquier[0][1] != {} or echiquier[0][2] != {} or echiquier[0][3] != {}:
                    ngroquet = False
            # début de tour
            if joueur==bot:
                coup=minimax(echiquier,2,bot,True)[0]
                choix=coup[0]
                deplacement=coup[1]
                echiquier[choix[0]][choix[1]]={}
                echiquier[deplacement[0]][deplacement[1]] = {"type":coup[2],"couleur":bot}
            else:
                afficher_echiquier(echiquier)
                print("Tour de", joueur)
                while True:
                    choix = input("pièce à jouer :")
                    fin = False
                    if len(choix) == 2:
                        choix = conversion(choix)
                        if echiquier[choix[0]][choix[1]] != {} and -1 < choix[0] < 8 and -1 < choix[1] < 8:
                            piece = echiquier[choix[0]][choix[1]]
                            print(piece["type"], piece["couleur"])
                            if joueur == piece["couleur"]:
                                if piece["type"] == "Roi":
                                    while not fin:
                                        deplacement = input("déplacer la pièce:")
                                        deplacement = conversion(deplacement)
                                        if joueur == "blanc":
                                            if (deplacement[0], deplacement[1]) in deplacement_roi(echiquier, choix,
                                                                                                   joueur,
                                                                                                   bproque and bproquet,
                                                                                                   bgroque and bgroquet):
                                                echiquier[choix[0]][choix[1]] = {}
                                                echiquier[deplacement[0]][deplacement[1]] = broi
                                                bproque, bgroque = False, False
                                                roque = deplacement[1] - choix[1]
                                                if roque in (-2, 2):
                                                    if joueur=="blanc":
                                                        echiquier[7][deplacement[1] - roque // 2] = btour
                                                    else :
                                                        echiquier[7][deplacement[1] - roque // 2] = ntour
                                                    if roque > 0:
                                                        echiquier[7][7] = {}
                                                    else:
                                                        echiquier[7][0] = {}
                                                fin = True
                                        else:
                                            if (deplacement[0], deplacement[1]) in deplacement_roi(echiquier, choix,
                                                                                                   joueur,
                                                                                                   nproque and nproquet,
                                                                                                   ngroque and ngroquet):
                                                echiquier[choix[0]][choix[1]] = {}
                                                echiquier[deplacement[0]][deplacement[1]] = nroi
                                                nproque, ngroque = False, False
                                                roque = deplacement[1] - choix[1]
                                                if roque in (-2, 2):
                                                    echiquier[0][deplacement[1] - roque // 2] = btour
                                                    if roque > 0:
                                                        echiquier[0][7] = {}
                                                    else:
                                                        echiquier[0][0] = {}
                                                fin = True
                                    break

                                elif echiquier[choix[0]][choix[1]]["type"] == "tour":
                                    while not fin:
                                        deplacement = input("déplacer la pièce:")
                                        deplacement = conversion(deplacement)
                                        if (deplacement[0], deplacement[1]) in deplacement_tour(echiquier, choix,
                                                                                                joueur):
                                            echiquier[choix[0]][choix[1]] = {}
                                            if joueur == "blanc":
                                                echiquier[deplacement[0]][deplacement[1]] = btour
                                                if choix == (7, 0):
                                                    bgroque = False
                                                elif choix == (7, 7):
                                                    bproque = False
                                            else:
                                                echiquier[deplacement[0]][deplacement[1]] = ntour
                                                if choix == (0, 0):
                                                    ngroque = False
                                                elif choix == (0, 7):
                                                    nproque = False
                                            fin = True
                                    break

                                elif echiquier[choix[0]][choix[1]]["type"] == "cavalier":
                                    while not fin:
                                        deplacement = input("déplacer la pièce:")
                                        deplacement = conversion(deplacement)
                                        if (deplacement[0], deplacement[1]) in deplacement_cavalier(echiquier, choix,
                                                                                                    joueur):
                                            echiquier[choix[0]][choix[1]] = {}
                                            if joueur == "blanc":
                                                echiquier[deplacement[0]][deplacement[1]] = bcavalier
                                            else:
                                                echiquier[deplacement[0]][deplacement[1]] = ncavalier
                                            fin = True
                                    break

                                elif echiquier[choix[0]][choix[1]]["type"] == "fou":
                                    while not fin:
                                        deplacement = input("déplacer la pièce:")
                                        deplacement = conversion(deplacement)
                                        if (deplacement[0], deplacement[1]) in deplacement_fou(echiquier, choix,
                                                                                               joueur):
                                            echiquier[choix[0]][choix[1]] = {}
                                            if joueur == "blanc":
                                                echiquier[deplacement[0]][deplacement[1]] = bfou
                                            else:
                                                echiquier[deplacement[0]][deplacement[1]] = nfou
                                            fin = True
                                    break

                                elif echiquier[choix[0]][choix[1]]["type"] == "reine":
                                    while not fin:
                                        deplacement = input("déplacer la pièce:")
                                        deplacement = conversion(deplacement)
                                        if (deplacement[0], deplacement[1]) in deplacement_reine(echiquier, choix,
                                                                                                 joueur):
                                            echiquier[choix[0]][choix[1]] = {}
                                            if joueur == "blanc":
                                                echiquier[deplacement[0]][deplacement[1]] = breine
                                            else:
                                                echiquier[deplacement[0]][deplacement[1]] = nreine
                                            fin = True
                                    break

                                elif echiquier[choix[0]][choix[1]] == bpion:
                                    while not fin:
                                        deplacement = input("déplacer la pièce:")
                                        deplacement = conversion(deplacement)
                                        pos, en_passant = deplacement_bpion(echiquier, choix, joueur, prec)
                                        if (deplacement[0], deplacement[1]) in pos:
                                            echiquier[choix[0]][choix[1]] = {}
                                            echiquier[deplacement[0]][deplacement[1]] = bpion
                                            if en_passant and echiquier[deplacement[0] + 1][deplacement[1]] == npion:
                                                echiquier[deplacement[0] + 1][deplacement[1]] = {}
                                            if deplacement[0] == 0:
                                                promotion(echiquier, (deplacement[0], deplacement[1]), joueur)
                                            fin = True
                                    break

                                elif echiquier[choix[0]][choix[1]] == npion:
                                    while not fin:
                                        deplacement = input("déplacer la pièce:")
                                        deplacement = conversion(deplacement)
                                        pos, en_passant = deplacement_npion(echiquier, choix, joueur, prec)
                                        if (deplacement[0], deplacement[1]) in pos:
                                            echiquier[choix[0]][choix[1]] = {}
                                            echiquier[deplacement[0]][deplacement[1]] = npion
                                            if en_passant and echiquier[deplacement[0] - 1][deplacement[1]] == bpion:
                                                echiquier[deplacement[0] - 1][deplacement[1]] = {}
                                            if deplacement[0] == 7:
                                                promotion(echiquier, (deplacement[0], deplacement[1]), joueur)
                                            fin = True
                                    break
                # analyse de fin de tour
                prec = (choix[0], choix[1]), (deplacement[0], deplacement[1]), \
                echiquier[deplacement[0]][deplacement[1]][
                    "type"]
                bvision = set()
                nvision = set()
                compo = {"bRoi": 0, "breine": 0, "btour": 0, "bfou": 0, "bcavalier": 0, "bpion": 0, "nRoi": 0,
                         "nreine": 0,
                         "ntour": 0, "nfou": 0, "ncavalier": 0, "npion": 0}
                for i in range(8):
                    for j in range(8):
                        if echiquier[i][j] != {}:
                            str_piece = echiquier[i][j]["couleur"][0] + echiquier[i][j]["type"]
                            compo[str_piece] += 1
                            if str_piece == "bRoi":
                                bvision |= deplacement_roi(echiquier, (i, j), "blanc", False, False)
                            elif str_piece == "breine":
                                bvision |= deplacement_reine(echiquier, (i, j), "blanc")
                            elif str_piece == "btour":
                                bvision |= deplacement_tour(echiquier, (i, j), "blanc")
                            elif str_piece == "bfou":
                                bvision |= deplacement_fou(echiquier, (i, j), "blanc")
                            elif str_piece == "bcavalier":
                                bvision |= deplacement_cavalier(echiquier, (i, j), "blanc")
                            elif str_piece == "bpion":
                                bvision |= (deplacement_bpion(echiquier, (i, j), "blanc", prec)[0])
                            elif str_piece == "nRoi":
                                nvision |= deplacement_roi(echiquier, (i, j), "noir", False, False)
                            elif str_piece == "nreine":
                                nvision |= deplacement_reine(echiquier, (i, j), "noir")
                            elif str_piece == "ntour":
                                nvision |= deplacement_tour(echiquier, (i, j), "noir")
                            elif str_piece == "nfou":
                                nvision |= deplacement_fou(echiquier, (i, j), "noir")
                            elif str_piece == "ncavalier":
                                nvision |= deplacement_cavalier(echiquier, (i, j), "noir")
                            elif str_piece == "npion":
                                nvision |= (deplacement_npion(echiquier, (i, j), "noir", prec)[0])

            # vérification de fin de partie
            if compo["bRoi"] == 0:
                print("victoire du joueur noir")
                break
            elif compo["nRoi"] == 0:
                print("victoire du joueur blanc")
                break
            # fin du tour
            changement = couleurs.copy()
            changement.remove(joueur)
            joueur = changement[0]
    while True:
        debut=input("Echecs\n 2joueurs\n joueur vs bot \n quitter")
        if debut=="quitter":
            break
        elif debut=="2joueurs":
            jeu(echiquier_base,"")
        elif debut=="bot":
            while True:
                couleur=input("choix de la couleur \n blanc \n noir \n aléatoire")
                couleurs = ["blanc", "noir"]
                if couleur=="aléatoire":
                    choix=couleurs[randint(0,1)]
                    jeu(echiquier_base, choix)
                    break
                else:
                    couleurs.remove(couleur)
                    choix=couleurs[0]
                    jeu(echiquier_base,choix)
                    break
jeu_complet()