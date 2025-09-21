import random 

numero_secreto = random.randint(1, 100)

adivinado = False
intentos = 0

while not adivinado:
    intento = int(input("Adivina el numero entre 1 y 100: "))
    intentos += 1

    if intento < numero_secreto:
        print("Muy bajo!")
    elif intento > numero_secreto:
        print("Muy alto!")
    else:
        print(f"🎉 Felicidades! Adivinaste el número en {intentos} intentos.")
        adivinado = True
