#programa3
#kimberly chavez
respuesta ="x"
prom=0
contador=0

while (respuesta !="N") or (respuesta !="n"):
    cal = float(input("inserta la calificacion"))
    prom+=cal
    contador+=1
    promedio=prom/cal
    respuesta=input("¿Deseas continuar [S] [N]?")
    if (respuesta=="N") or (respuesta=="n"):
      break
promedio=prom/contador
print("El promedio de la calificacion es:",promedio)
print("El programa ha terminado")