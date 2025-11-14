print("Bienvenue !👍")

utilisateurs=[]
#On va dire quec'est le titre de la page
nombre=3
for i in range(nombre):

    nom=str(input("Quel est votre nom?😀")).capitalize()
    #je demande le nom de l'utilisateur
    age=int(input("Quel est votre age?😀"))
    #je demande l'age de l'utilisateur

    if age >=18:
        print ("Tu es majeur")

    else:
        print ("Tu es mineur")

    personne ={
        "nom" : nom,

        "age" : age,

    }
    utilisateurs.append(personne)



for l in utilisateurs:
    print("Je m'appelle ",l["nom"], "J'ai",l["age"],"ans")
    #2 personnes sont dans le dictionnaire jusqu'ici