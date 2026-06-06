 import random
def jugar():
   
    lista=["piedra","papel","tijera"]
    computadora=lista[random.randint(0,2)]
    eleccion_jugador=str(input("eliga :piedra ,papel o tijera "))
    while eleccion_jugador.lower() not in lista:
        print("Seleccion incorrecta,seleccione nuevamente")
        eleccion_jugador=str(input("eliga :piedra ,papel o tijera"))
    print("Seleccion correcta")
    
    if eleccion_jugador==computadora:
        return("Es un empate")
    elif eleccion_jugador=="piedra"and computadora=="tijera" or eleccion_jugador=="tijera"and computadora=="papel" or eleccion_jugador=="papel" and computadora=="piedra":
        print("tu rival a jugado:" + computadora)
        return("¡¡Felicidades!! Has ganado")
    else:
        print("tu rival a jugado:" + computadora)
        return("Gana la computadora")
print("Hola,bienvenido al juego de piedra papel o tijeras")
seguir_jugando="si"
while seguir_jugando.lower()=="si":
    print(jugar())
    seguir_jugando=str(input("desea seguir jugando(si/no)"))
       
    



        
    
    
    
