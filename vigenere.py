def chiffrer(texte, cle):
    cle = [c for c in cle.upper() if c.isalpha()]
    resultat = ""
    i = 0
    for c in texte:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            decalage = ord(cle[i % len(cle)]) - ord('A')
            resultat += chr((ord(c) - base + decalage) % 26 + base)
            i += 1
        else:
            resultat += c
    return resultat

def dechiffrer(texte, cle):
    cle = [c for c in cle.upper() if c.isalpha()]
    resultat = ""
    i = 0
    for c in texte:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            decalage = ord(cle[i % len(cle)]) - ord('A')
            resultat += chr((ord(c) - base - decalage) % 26 + base)
            i += 1
        else:
            resultat += c
    return resultat
