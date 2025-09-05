import random


numero_secreto = random.randint(1,100)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("¡Bienvenido al juego de adivinar el numero secreto! Tienes 5 intentos")

while not adivinado and cant_intentos < cant_max_intentos:
    entrada = input("introduce un numero del 1 al 99: ")
    numero = int(entrada)

    if numero == numero_secreto:
        print("¡Felicidades has adivinado el numero secreto!")
        adivinado = True
    elif numero < numero_secreto:
        print("El numero es mayor al ingresado")
    else:
        print("El numero es menor al ingresado")    
    cant_intentos += 1

if not cant_intentos < cant_max_intentos and not numero == numero_secreto:
    print("¡Game over!")
