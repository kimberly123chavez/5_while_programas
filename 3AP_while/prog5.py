#programa5
#kimberly chavez
meses="x"
while (meses !="NINGUNO") or (meses !="ninguno"):
    print("Si deseas continiar inserta el nombre de meses")
    meses=input("¿Deseas continuar [S] [N]?")
    if (meses== "NINGUNO") or (meses=="ninguno"):
        break
print("El programa ha terminado")