# fonction print
print("Hello, my name is Maria!")
print("I'm learning Python.") 
print("Aprendo do zero python.")
print("Je devrais utiliser le tutoriel comme support") 
print("Je devrais utiliser le tutoriel comme support")
#exercice  Python Syntax
if 5 > 2:
  print("Five is greater than two!")
if 10 > 3:
    print("10 is greater than 3")
if 9 < 5:
    print("2 is smaller than 5")

age = 12
if age > 18:
   print("tu es majeur")
   # test exercicio 2
   if 5 > 2:
    print("Five is greater than two!")

if 3 > 8:
    print("tres e maior que oito")

 # exercice  - Python Output
print("Hello, World!")  # This is a comment after the code

# Usamos o jogo da velha (#) para fazer comentários, eles não aparecem no resultado
print("Python comments are ignored by the interpreter")
# exercicio 4
x = 50
y = "Michelle"
print(x)
print(y)
# exercicio
# 🥞 Lista de compras para fazer crepes

# Ingredientes iniciais
compras = ["farinha", "ovos", "açúcar", "leite"]

print("🧺 Ingredientes iniciais:")
print(compras)

# Adicionando novos itens
compras.append("manteiga")
compras.append("rum")
print("\n🧈 Depois de adicionar manteiga e rum:")
print(compras)

# Corrigindo um item (trocando leite por 'leite integral')
compras[3] = "leite integral"
print("\n🥛 Corrigindo um item:")
print(compras)

# Removendo algo (exemplo: esqueceu o rum)
compras.remove("rum")
print("\n🚫 Removendo um item:")
print(compras)

# 🧑‍🍳 Modo de preparo
print("\n👩‍🍳 Modo de preparo:")
print("1️⃣ Misture tudo numa tigela.")
print("2️⃣ Aqueça a frigideira e despeje porções pequenas.")
print("3️⃣ Doure por cerca de 1 minuto de cada lado.")
print("🍽️ Essa receita serve 6 pessoas. Bon appétit! 😋")
# exercicio
# 💬 Creating a set (collection with unique values)
fruits = {"apple", "banana", "cherry", "apple"}  # 'apple' appears twice
# 💬 Displaying the set
print("Fruits set:")
print(fruits)  # duplicates are removed automatically
# 💬 Adding a new item
fruits.add("orange")
print("\nAfter adding orange:")
print(fruits)
# 💬 Removing an item
fruits.remove("banana")
print("\nAfter removing banana:")
print(fruits)
# 💬 Checking the type
print("\nType of variable:")
print(type(fruits))

print("Bienvenue !")

utilisateurs=[]
#On va dire quec'est le titre de la page
nombre=3
for i in range(nombre):

    nom=input("👍45Quel est votre nom?")
    #je demande le nom de l'utilisateur
    age=int(input("Quel est votre age?"))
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
    print("Je m'appelle ",l["nom"], "J'ai",l["age","ans"])
    #2 personnes sont dans le dictionnaire jusqu'ici
﻿
