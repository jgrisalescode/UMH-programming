import csv

# Calculemos la media por jugador
jugadores: list[str] = ["ana", "luis", "eva", "carlos", "ana", "luis", "eva", "carlos"]
minutos: list[int] = [34, 12, 45, 28, 20, 51, 39, 15]

suma: dict[str, int] = {}
cuenta: dict[str, int] = {}
for i in range(len(jugadores)):
    nombre: str = jugadores[i]
    suma[nombre] = suma.get(nombre, 0) + minutos[i]
    cuenta[nombre] = cuenta.get(nombre, 0) + 1

for nombre in suma:
    print(nombre, suma[nombre] / cuenta[nombre])


cabecera: list[str] = ["jugador", "resultado", "minutos", "movimientos"]