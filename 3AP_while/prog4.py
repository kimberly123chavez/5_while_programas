#programa4
#kimberly chavezrf`+

respuesta ="x"
multi=0
while (respuesta !="N") or (respuesta !="n"):
    num = int(input("Ingresa un numero"))
    multi=num*2
    print("El doble del numero es: ",multi)
    respuesta=input("¿Deseas continuar [S] [N]?")
    if (respuesta== "N") or (respuesta=="n"):
        break
print("El doble del numero es:",suma)
print("El programa ha terminado")