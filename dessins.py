"""Dessins pour le graphe de contributions GitHub (années 2018 à 2024).
Chaque année = grille de 7 lignes (dimanche..samedi) x 53 colonnes (semaines).
Niveaux 0..4 ; chaque niveau correspond à un nombre de commits vides datés ce jour-là."""
import datetime as dt, math, json, sys

COMMITS = {1: 1, 2: 3, 3: 6, 4: 10}
# années où de vrais commits privés existent déjà : dessin renforcé pour rester lisible
FACTEUR = {2020: 4, 2021: 4, 2023: 4}

F = {  # police 3x5
 'A':["010","101","111","101","101"],'B':["110","101","110","101","110"],'C':["011","100","100","100","011"],
 'D':["110","101","101","101","110"],'E':["111","100","110","100","111"],'G':["011","100","101","101","011"],
 'H':["101","101","111","101","101"],'I':["1","1","1","1","1"],'L':["100","100","100","100","111"],
 'N':["1001","1101","1011","1001","1001"],'O':["010","101","101","101","010"],'R':["110","101","110","101","101"],
 'S':["011","100","010","001","110"],'T':["111","010","010","010","010"],'U':["101","101","101","101","111"],
 'W':["10001","10001","10101","10101","01010"],'Y':["101","101","010","010","010"],'P':["110","101","110","100","100"],
 '<':["001","010","100","010","001"],'>':["100","010","001","010","100"],'/':["001","001","010","100","100"],
 '+':["000","010","111","010","000"],' ':["0","0","0","0","0"],
}

def vide(): return [[0]*53 for _ in range(7)]

def texte(g, s, col, niveau=4, ligne=1):
    for ch in s:
        m = F[ch]
        for r, row in enumerate(m):
            for c, v in enumerate(row):
                if v == '1' and 0 <= col+c < 53: g[ligne+r][col+c] = niveau
        col += len(m[0]) + 1
    return col

def largeur(s): return sum(len(F[c][0]) + 1 for c in s) - 1

def centre(g, s, a=1, b=52, niveau=4):
    texte(g, s, a + (b - a + 1 - largeur(s)) // 2, niveau)

def d2018():
    g = vide(); centre(g, "HELLO WORLD", 10, 52); return g  # après la création du compte (mars 2018)

def d2019():  # double hélice d'ADN
    g = vide(); P = 16
    def rang(c, signe): return round(3 + signe * 3 * math.sin(2 * math.pi * (c - 1) / P))
    for c in range(1, 52):
        ra, rb = rang(c, 1), rang(c, -1)
        if c % 2 == 1 and abs(ra - rb) > 1:
            for r in range(min(ra, rb) + 1, max(ra, rb)): g[r][c] = 1
        for signe, niv in ((1, 4), (-1, 3)):
            r0, r1 = rang(c, signe), rang(c + 1, signe) if c < 51 else rang(c, signe)
            g[r0][c] = max(g[r0][c], niv)
            pas = 1 if r1 > r0 else -1
            for r in range(r0 + pas, r1, pas): g[r][c] = max(g[r][c], niv)
    return g

def d2020():  # électrocardiogramme
    g = vide()
    for c in range(1, 52): g[4][c] = 2
    for x in range(3, 50, 12):
        for r, cc in [(3,x),(4,x+1),(5,x+2),(0,x+3),(1,x+3),(2,x+3),(3,x+3),(6,x+4),(5,x+4),(4,x+5),(3,x+7),(3,x+8)]:
            if cc < 52: g[r][cc] = 4
        for cc in (x+1, x+2, x+4, x+5, x+7, x+8):
            if cc < 52 and g[4][cc] == 2 and any(g[r][cc] == 4 for r in range(7) if r != 4): g[4][cc] = 0
    return g

def d2021():  # chromatogramme LC-MS
    g = vide()
    pics = [(5,3,1.2),(11,6,1.6),(15,4,1.0),(21,7,2.0),(26,5,1.3),(31,2,0.8),(36,6,1.5),(41,4,1.1),(46,5,1.4),(49,3,0.9)]
    for c in range(1, 52):
        h = sum(H * math.exp(-((c - x) / s) ** 2) for x, H, s in pics)
        h = min(7, round(h))
        for k in range(h):
            g[6 - k][c] = 4 if k == h - 1 else 2
    return g

def d2022():  # fusée et traînée
    g = vide()
    fusee = ["0000000000",
             "1110000000",
             "0111111100",
             "0111111111",
             "0111111100",
             "1110000000",
             "0000000000"]
    x0 = 38
    for r, row in enumerate(fusee):
        for c, v in enumerate(row):
            if v == '1': g[r][x0 + c] = 4
    g[3][x0 + 7] = 1  # hublot
    for c in range(4, 37):
        g[3][c] = 1 if c < 20 else (2 if c < 30 else 3)
        if c % 4 == 0 and c > 24: g[2][c] = 1; g[4][c] = 1
    for r, c in [(0,6),(1,14),(6,10),(0,22),(5,19),(6,28),(0,31),(1,50)]: g[r][c] = 2
    return g

def d2023():
    g = vide(); centre(g, "RUST + TS"); return g

def d2024():
    g = vide(); centre(g, "DIGITAL TWIN"); return g

ANNEES = {2018: d2018, 2019: d2019, 2020: d2020, 2021: d2021, 2022: d2022, 2023: d2023}

def jours(annee):
    """(date, niveau) pour chaque case dessinée, selon la grille GitHub de l'année."""
    g = ANNEES[annee]()
    j1 = dt.date(annee, 1, 1)
    dim0 = j1 - dt.timedelta(days=(j1.weekday() + 1) % 7)  # dimanche de la 1re colonne
    out = []
    for c in range(53):
        for r in range(7):
            if g[r][c]:
                d = dim0 + dt.timedelta(days=7 * c + r)
                if d.year == annee: out.append((d, g[r][c]))
    return out

if __name__ == "__main__":
    if sys.argv[1:] == ["apercu"]:
        print(json.dumps({a: f() for a, f in ANNEES.items()}))
    else:
        tot = 0
        for a in ANNEES:
            n = sum(COMMITS[l] for _, l in jours(a)); tot += n
            print(a, len(jours(a)), "cases,", n, "commits")
        print("total", tot)
