import random as rd

jugador1 = str(input("Escriba el nombre del jugador 1: "))
jugador2 = str(input("Escriba el nombre del jugador 2: "))
jugadores = [jugador1, jugador2]
class TresEnRaya:
    def __init__(self, jugador1, jugador2, tablero):
        self.nombrePlayer1 = jugador1
        self.nombrePlayer2 = jugador2
        tableroConNumeros = [[1, 2, 3], 
                             [4, 5, 6], 
                             [7, 8, 9]]
        tableroSinNumeros = [[-,-,-,],
                             [-,-,-],
                             [-,-,-]]
        primerTurno = rd.choice(jugadores)
    def mostrarTablero(con_numeros = True):
        if con_numeros == True:
            print(tableroConNumeros)
        elif con_numeros == False:
            print(tableroSinNumeros)
    def colocarFicha(jugador, posicion):
        fichaJugador1 = "X"
        fichaJugador2 = "O"
        if jugador == jugador1:
            ficha = fichaJugador1
        elif jugador == jugador2:
            ficha = fichaJugador2
        posicion = int(input("En que posicion va a poner su ficha? (1-9): "))
        while posicion > 9 or posicion < 1 :
            print("Error, escoja un numero del 1 al 9")
            posicion = int(input("En que posicion va a poner su ficha? (1-9): "))
        if con_numeros == True:
            tableroConNumeros.pop
            tableroConNumeros.append(ficha)
        elif con_numeros == False:
            tableroSinNumeros.pop
            tableroSinNumeros.append(ficha)
    def verificarGanador(): 
        for i in tableroConNumeros: 
            if tableroConNumeros[0] == tableroConNumeros[1] == tableroConNumeros[2]:
                ganador = True
            else: 
                ganador = False
        return ganador
    def actualizarVictorias():
        num1 = 0
        num2 = 0
        if verificarGanador() == True:
            num1 = num1+1
            num2 = num2+1
        victorias = {
            jugador1 : num1
            jugador2 : num2
        }
    def tableroLleno():
        if con_numeros == True:
            if tableroConNumeros[0] == ficha and tableroConNumeros[1]==ficha and tableroConNumeros[2]== ficha:
                print("empate, todos los casilleros llenos")
                return True
        elif con_numeros == False:
            if tableroConNumeros[0] == ficha and tableroConNumeros[1]==ficha and tableroConNumeros[2]== ficha:
                print("Empate, todos los casilleros llenos")
                return True
    def reiniciar():
        tableroConNumeros = [[1, 2, 3], 
                             [4, 5, 6], 
                             [7, 8, 9]]
        
        tableroSinNumeros = [[-,-,-],
                             [-,-,-],
                             [-,-,-]]