fruits= {
    "pomme": "rouge",
    "banane": "jaune",
    "orange": "orange"
}
fruits['kiwi'] = "vert"
print(fruits)
couleur_banane = fruits ["banane"]
fruits["pomme"]= "vert"
print(couleur_banane)
print(fruits)
del fruits["banane"]
print(fruits)