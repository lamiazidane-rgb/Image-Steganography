def _grille(cle):
    cle = cle.upper().replace('J', 'I')
    seen, grille = set(), []
    for c in cle + 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if c.isalpha() and c not in seen:
            seen.add(c)
            grille.append(c)
    return grille

def _pos(grille, c):
    i = grille.index(c)
    return i // 5, i % 5

def chiffrer(texte, cle):
    grille = _grille(cle)
    t = [c for c in texte.upper().replace('J', 'I') if c.isalpha()]
    paires = []
    i = 0
    while i < len(t):
        a = t[i]
        b = t[i+1] if i+1 < len(t) else 'X'
        if a == b:
            b = 'X'
            i += 1
        else:
            i += 2
        paires.append((a, b))
    resultat = ""
    for a, b in paires:
        ra, ca = _pos(grille, a)
        rb, cb = _pos(grille, b)
        if ra == rb:
            resultat += grille[ra*5 + (ca+1)%5] + grille[rb*5 + (cb+1)%5]
        elif ca == cb:
            resultat += grille[((ra+1)%5)*5 + ca] + grille[((rb+1)%5)*5 + cb]
        else:
            resultat += grille[ra*5 + cb] + grille[rb*5 + ca]
    return resultat

def dechiffrer(texte, cle):
    grille = _grille(cle)
    t = [c for c in texte.upper().replace('J', 'I') if c.isalpha()]
    paires = [(t[i], t[i+1]) for i in range(0, len(t)-1, 2)]
    resultat = ""
    for a, b in paires:
        ra, ca = _pos(grille, a)
        rb, cb = _pos(grille, b)
        if ra == rb:
            resultat += grille[ra*5 + (ca-1)%5] + grille[rb*5 + (cb-1)%5]
        elif ca == cb:
            resultat += grille[((ra-1)%5)*5 + ca] + grille[((rb-1)%5)*5 + cb]
        else:
            resultat += grille[ra*5 + cb] + grille[rb*5 + ca]
    return resultat
