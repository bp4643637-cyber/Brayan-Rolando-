while True:
    nombre = input("escribe tu nombre: ")
    if nombre.isalpha():
        break
    print("Eror en el nombre.Intentelo de nuevo: ")

while True:
        edad = input("escribe tu edad: ")
        if edad.isdigit():
            break
        print("Eror en la edad")

while True:
            carnet = input("ingresa tu numero unico de persona")
            if carnet.isalnum():
                break
                print("Eror en el crnet")
print(nombre)
print(edad)
print(carnet)
                