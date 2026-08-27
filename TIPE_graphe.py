import random
import numpy as np
from time import time
import matplotlib.pyplot as pl
import scipy as sp
import networkx as nx

nombre_sommet = 50
nombre_arete = 8

def graphe_aleatoire(n, N):
    """
    création d'un graphe ayant n sommets et N arêtes sous forme d'un tableau
    """
    assert 0<= N <= n * (n - 1) // 2
    liste_aretes = [(i, j) for i in range(n) for j in range(i + 1, n)]
    arete = random.sample(liste_aretes, N)
    graphe = np.zeros((n, n), dtype=int)
    for element in arete:
        graphe[element[0], element[1]] = graphe[element[1], element[0]] = 1
    return graphe

def cycle_valide(G, chemin):
    n = len(chemin)
    if n != len(G):
        return False
    for i in range(n):
        a = chemin[i]
        b = chemin[(i + 1) % n]
        if G[a][b] == 0:
            return False
    return True

def critere_Ore(G,degres):
    """
    G : matrice d'adjacence
    Retourne True si le critère d'Ore est vérifié.
    """
    n = len(G)
    # parcours de tous les couples de sommets non adjacents
    for u in range(n):
        for v in range(u + 1, n):
            if G[u][v] == 0:
                if degres[u] + degres[v] < n:
                    return False
    return True

def est_2_connexe(G):
    n = len(G)
    visite = [False] * n
    disc = [0] * n
    low = [0] * n
    parent = [-1] * n
    temps = [0]
    def dfs(u):
        visite[u] = True
        disc[u] = low[u] = temps[0]
        temps[0] += 1
        fils = 0
        for v in range(n):
            if G[u][v]==1:
                if not visite[v]:
                    parent[v] = u
                    fils += 1
                    if not dfs(v):  # propagation False si SCC trouvée
                        return False
                    low[u] = min(low[u], low[v])
                    if (parent[u] == -1 and fils > 1) or (parent[u] != -1 and low[v] >= disc[u]):
                        return False  # point d'articulation trouvé
                elif v != parent[u]:
                    low[u] = min(low[u], disc[v])
        return True

    if not dfs(0):  # si point d'articulation dès le départ
        return False
    if not all(visite):  # graphe non connexe
        return False
    return True

def parcours_heuristique(G, debut):
    n = len(G)
    visite = [False] * n
    chemin = [debut]
    visite[debut] = True
    for _ in range(n - 1):
        u = chemin[-1]

        # voisins non visités
        candidats = [v for v in range(n) if G[u][v] == 1 and not visite[v]]
        if not candidats:
            return None  # blocage

        # exploration de voisin de plus faible degré restant
        def degre_restant(v):
            return sum(1 for w in range(n) if G[v][w] == 1 and not visite[w])

        suivant = min(candidats, key=degre_restant)
        chemin.append(suivant)
        visite[suivant] = True
    return chemin


def deux_opt(G, chemin):
    """chemin: liste de n sommets (permutation).
    Essaie de construire un cycle hamiltonien à partir du chemin en argument
    et retourne le chemin modifié et si un cycle hamiltonien a été trouvé"""
    n = len(chemin)
    if n <= 3:
        return chemin, cycle_valide(G, chemin)
    ameliore = True
    echange = 0
    while ameliore and echange < n:
        ameliore = False
        echange += 1
        # test des échanges d'arêtes (i, i+1) et (j, j+1) pour i<j
        for i in range(n - 1):
            a = chemin[i]
            b = chemin[i + 1]
            for j in range(i + 2, n - (0 if i > 0 else 1)):  # vérification que les arêtes sont disjointes et non adjacentes
                c = chemin[j]
                d = chemin[(j + 1) % n]
                #les arêtes (a, b) et (c, d) doivent exister, ainsi que (a, c) et (b, d).
                if G[a][b] == 0 or G[c][d] == 0:
                    continue
                if G[a][c] == 1 and G[b][d] == 1:
                    nouveau_chemin = chemin[:i + 1] + list(reversed(chemin[i + 1:j + 1])) + chemin[j + 1:]
                    chemin = nouveau_chemin
                    ameliore = True
                    break
            if ameliore:
                break
        if cycle_valide(G,chemin):
            return chemin,True
    return chemin, cycle_valide(G, chemin)


def constrution_et_amelioration(G, debut):
    chemin = parcours_heuristique(G, debut)
    if chemin is None:
        return None  #la construction a échoué.
    # essai de fermeture du cycle
    if cycle_valide(G, chemin):
        return chemin + [chemin[0]]
    # essai par 2-opt
    nouveau_chemin, ok = deux_opt(G, chemin)
    return ok


def backtracking(graphe, chemin, visite) -> bool:
    taille=len(graphe)
    if len(chemin) == taille and graphe[chemin[-1], 0] == 1:
        chemin.append(0)
        return True
    for voisin in range(taille):
        if graphe[chemin[-1], voisin] == 1 and not visite[voisin]:
            visite[voisin] = True
            chemin.append(voisin)
            if backtracking(graphe, chemin, visite):
                return True
            else:
                visite[voisin] = False
                chemin.pop()
    return False

def est_hamiltonien_poly(graphe,ordre):
    taille = len(graphe)
    degres = np.sum(graphe, axis=0)
    degre_min = np.min(degres)
    for el in ordre:
        if el==0:
            if not est_2_connexe(graphe):
                return False, 0
        elif el==1:
            if degre_min > taille // 2:  # critère de Dirac
                return True, 1
        elif el==2:
            if critere_Ore(graphe, degres):
                return True, 2
        elif el==3:
            for i in range(taille):
                if constrution_et_amelioration(graphe, i):
                    return True, 3
        else:
            val_propres = sp.linalg.eigvalsh(graphe)
            G = nx.from_numpy_array(graphe)
            connectivite = nx.node_connectivity(G)
            if el==4:
                if val_propres[-1] > taille - 3 + 1e-12: #critère de Benediktovish
                    return True, 4
            elif el==5:
                G_laplace = np.zeros((taille, taille), dtype=int)
                for i in range(taille):
                    for j in range(taille):
                        if i == j:
                            G_laplace[i, j] = degres[i]
                        else:
                            G_laplace[i, j] = -graphe[i, j]
                val_propres_laplace = sp.linalg.eigvalsh(G_laplace)
                val_propres_laplace_abs = [abs(v) for v in val_propres_laplace]
                val_propres_laplace_abs.sort()
                if taille < connectivite + val_propres_laplace_abs[-connectivite + 1] - 1e-12: #critère de Li
                    return True, 5
    return None, -1

tests=["2-connexité", "critère de Dirac" , " critère d'Ore" ,"construction heuristique", "critère de Benediktovish", "critère de Li"]

def est_hamiltonien(graphe, heuristique):
    taille = len(graphe)
    degres = np.sum(graphe, axis=0)
    degre_min = np.min(degres)
    if degre_min < 2:  #verification que le graphe est 2-connexe
        return False,True
    """
    if degre_min > taille // 2:  #test du critère de Dirac
        return True,True
    if critere_Ore(graphe, degres):
        return True,True
    """
    if heuristique:
        for i in range (taille):
            if constrution_et_amelioration(graphe, i):
                return True,True
        val_propres = sp.linalg.eigvalsh(graphe)
        if val_propres[-1] > taille - 3 + 1e-12:
            return True,True
        G=nx.from_numpy_array(graphe)
        connectivite=nx.node_connectivity(G)
        if connectivite<2:
            return False,True
        G_laplace=np.zeros((taille, taille), dtype=int)
        for i in range(taille):
            for j in range(taille):
                if i==j:
                    G_laplace[i,j]=degres[i]
                else:
                    G_laplace[i,j]=-graphe[i,j]
        val_propres_laplace = sp.linalg.eigvalsh(G_laplace)
        val_propres_laplace_abs=[abs(v) for v in val_propres_laplace]
        val_propres_laplace_abs.sort()
        if taille< connectivite+ val_propres_laplace_abs[-connectivite+1]:
            return True,True
    visite = [False] * taille
    visite[0] = True
    chemin = [0]
    resutat = backtracking(graphe, chemin, taille, visite)
    return resutat,False


def complexite_temps(taille, nb_test, heuristique):
    nb_aretes = [i for i in range(taille, taille * (taille - 1) // 2 + 1)]
    temps = []
    proportion_ham = []
    proportion_poly = []
    for arete in nb_aretes:
        nb_ham = 0
        nb_poly = 0
        debut = time()
        for i in range(nb_test):
            graphe = graphe_aleatoire(taille, arete)
            test,poly = est_hamiltonien(graphe, heuristique)
            if test:
                nb_ham += 1
            if poly:
                nb_poly+=1
        fin = time()
        temps.append((fin - debut) / nb_test)
        proportion_ham.append(nb_ham / nb_test)
        proportion_poly.append(nb_poly/nb_test)
        print(arete)
    pl.plot(nb_aretes, temps, '-')
    pl.xlabel("nombre d'arêtes")
    pl.ylabel("temps de calcul (s)")
    pl.grid()
    pl.show()
    pl.plot(nb_aretes, proportion_ham, '-')
    pl.xlabel("nombre d'arêtes")
    pl.ylabel("proportion de graphes hamiltoniens")
    pl.grid()
    pl.show()
    pl.plot(nb_aretes, proportion_poly, '-')
    pl.xlabel("nombre d'arêtes")
    pl.ylabel("proportion de résolution en temps polynomial")
    pl.grid()
    pl.show()

def test_polynomial(taille, nb_test,ordre):
    nb_aretes = [i for i in range(taille, taille * (taille - 1) // 2 + 1)]
    proportion_poly = []
    proportion_suc=[]
    proportion_ech=[]
    proportion_arg=[[] for _ in range (6)]
    compteur=0
    for arete in nb_aretes:
        nb_poly = 0
        nb_arg=[0 for _ in range (6)]
        nb_suc = 0
        nb_ech = 0
        for i in range(nb_test):
            graphe = graphe_aleatoire(taille, arete)
            test,arg = est_hamiltonien_poly(graphe,ordre)
            if test is not None:
                nb_poly += 1
                nb_arg[arg]+=1
                if test is True:
                    nb_suc+=1
                else:
                    nb_ech+=1
            else:
                compteur+=1
        proportion_poly.append(nb_poly / nb_test)
        proportion_suc.append(nb_suc / nb_test)
        proportion_ech.append(nb_ech / nb_test)
        for i in range(6):
            proportion_arg[i].append(nb_arg[i]/nb_test)
        print(arete)
    pl.plot(nb_aretes, proportion_poly, '-')
    proportion_un=[1-proportion_ech[i]-proportion_suc[i] for i in range (len(proportion_ech))]
    for i in range(6):
        pl.plot(nb_aretes, proportion_arg[i],label=tests[i])
    pl.xlabel("nombre d'arêtes")
    pl.ylabel("proportion de résolution en temps polynomial")
    pl.grid()
    pl.show()
    pl.stackplot(nb_aretes, proportion_suc, proportion_un, proportion_ech,colors=["green","yellow","red"],labels=["hamiltonien", "non déterminé", "non hamiltonien"])
    pl.xlabel("nombre d'arêtes")
    pl.ylabel("proportion de résolution en temps polynomial")
    pl.grid()
    pl.show()
    print(compteur/nb_test/(taille*(taille-1)/2-taille)*100)
"""
M=graphe_aleatoire(nombre_sommet, nombre_arete)
L=[np.linalg.matrix_power(M,k) for k in range(1,nombre_sommet+1)]
print(L)
"""
"""
complexite_temps(nombre_sommet, 1000, False)
"""

test_polynomial(nombre_sommet, 100,[0,1,2,3,4,5])

