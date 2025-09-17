respuesta ="x"
while (respuesta !="N") or (respuesta !="n"):
    respuesta=input("¿Deseas continuar [S] [N]?")
    if (respuesta== "N") or (respuesta=="n"):
        break
print("El programa ha terminado")