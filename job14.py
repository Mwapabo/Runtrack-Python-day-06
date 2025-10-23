def my_long_word(n, sentence):
    mot = ""
    mots_utiles = ""
    espace = " "
    i = 0

    while i < longueur(sentence):
        caractere = sentence[i]

        if caractere != " ":
            mot += caractere
        else:
            if longueur(mot) > n:
                mots_utiles += mot + espace
            mot = ""
        i += 1

    if longueur(mot) > n:
        mots_utiles += mot
    return mots_utiles

def longueur(texte):
    compteur = 0
    for _ in texte:
        compteur += 1
    return compteur

resultat = my_long_word(2,"La peur est le chemin vers le côté obscur, la peur mène à la colère, la colère mène à la haine, la haine mène à la souffrance")
print(resultat)