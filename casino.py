from random import randint
from math import ceil
def parite(nbre:int):
    if nbre % 2 == 0 :
        return "noir"
    else:
        return "rouge"

print("Bienvenue dans le jeu de casino.Ici seul le pouvoir de la chance compte.Etes-vous pret à rentabiliser votre argent?")
code= int(input(" Entrer le chiffre 0 pour lancer le jeu ou le chiffre 1 pour quitter le jeu:"))
assert code == 0 ," Parti terminée!"
print (" Que le jeu commence...")
while True:
    choix= int(input("Entrer le  nombre qui vous permettra de remporter la partie:"))
    somme= int(input (" Entrer la somme que vous souhaitez misée:"))
    try:
        if 0>choix or 49<choix or somme<=0 :
            raise ValueError
    except ValueError:
        print(" Error: Veuillez entrer un numéro de jeu compris entre 0 et 49.Egalement vous devriez mixée une somme supérieure à 0.")
        continue
    else:
        break
nombre= randint(0,49)
if nombre == choix :
    gain= somme+( somme*3)
elif parite(nombre) == parite(choix):
    gain = ceil(somme + ( somme/2))
else:
    gain = 0

if nombre == choix or parite(nombre)== parite(choix) :
    print(" Bravo! Vous avez gagné une somme de :", gain,"F")
else:
    print(" Dommage vous avez perdu.Neamoins tentez encore la chance vous sourira! ")


    
    


