def chiffrer(texte, cle):
    cle = int(cle) % 26
    resultat = ""
    for c in texte:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            resultat += chr((ord(c) - base + cle) % 26 + base)
        else:
            resultat += c
    return resultat

def dechiffrer(texte, cle):
    return chiffrer(texte, -int(cle))
