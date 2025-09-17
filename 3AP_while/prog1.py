#programa2
#kimberly chavez
ciudad="x"
while (ciudad !="N") or (ciudad !="n"):
    print("Si deseas continuar escribe el nombre de una ciudad")
    ciudad=input("¿Deseas continuar [S] [N]?")
    if (ciudad == "N") or (ciudad == "n"):
        break
print("El programa ha terminado")