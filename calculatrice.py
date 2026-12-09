nombre1 = input("saisissez un nombre")
nombre2 = input("saisissez un nombre")


if nombre1.isnumeric() and nombre2.isnumeric():
    nombre1 = int(nombre1)
    nombre2 = int(nombre2)
else:
     raise SystemExit

operation = input("+,-,*")
if operation =="+":
    print(nombre1+nombre2)
elif operation =="-":
    print(nombre1-nombre2)
elif operation =="*":
    print(nombre1*nombre2)
else:
    print("veuillez entrez un symbole valide")

def addition():
    print(nombre1+nombre2)