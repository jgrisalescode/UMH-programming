import csv

partidas: list[tuple[str, float]] = []

estadisticas: dict[str, dict[str, int|float]] = {
    "minutos": {
        "media": 0,
        "minimo": 0,
        "maximo": 0
    },
    "partidas": {
        "total": 0
    },
    "resultado": {
        "victoria": 0,
        "derrota": 0,
        "tablas": 0
    }
}


def getAverage(numbers: list[int|float]) -> float:
    sum: float = 0
    for number in numbers:
        sum = sum + number
    return sum / len(numbers)


def getMin(numbers: list[int|float]) -> int|float:
    min: int|float = numbers[0]
    for number in numbers:
        if number < min:
            min = number
    return min


def getMax(numbers: list[int|float]) -> int|float:
    max: int|float = numbers[0]
    for number in numbers:
        if number > max:
            max = number
    return max


def getMedian(numbers: list[int|float]) -> int|float:
    ordered: list[int|float] = sorted(numbers)

    if len(ordered) % 2 != 0:
        median_position: int = (len(ordered) // 2) + 1
        return ordered[median_position]
    else:
        median_position: int = len(ordered) // 2
        return (ordered[median_position] + ordered[median_position + 1]) / 2


with open("partidas.csv", newline="") as fichero:
    lector = csv.DictReader(fichero)
    minutos: list[int|float] = []
    victorias: int = 0
    derrotas: int = 0
    tablas: int = 0

    for partida in lector:
        try:
            minuto: int = int(partida.get("minutos"))
            minutos.append(minuto)

            match partida.get("resultado"):
                case "victoria":
                    victorias = victorias + 1
                case "derrota":
                    derrotas = derrotas + 1
                case "tablas":
                    tablas = tablas + 1
                case _:
                    print(f"Resultado desconocido {partida.get("resultado")}")
        except:
            print("Fichero csv con formato invalido")
            raise ValueError

    estadisticas["minutos"]["media"] = getAverage(numbers=minutos)
    estadisticas["minutos"]["minimo"] = getMin(numbers=minutos)
    estadisticas["minutos"]["maximo"] = getMax(numbers=minutos)
    estadisticas["minutos"]["mediana"] = getMedian(numbers=minutos)
    estadisticas["resultado"]["victoria"] = victorias
    estadisticas["resultado"]["derrota"] = derrotas
    estadisticas["resultado"]["tablas"] = tablas
    total_partidas: int = victorias + derrotas + tablas
    estadisticas["partidas"]["total"] = total_partidas
    partidas.append(("victorias", victorias / total_partidas * 100))
    partidas.append(("derrotas", derrotas / total_partidas * 100))
    partidas.append(("tablas", tablas / total_partidas * 100))


print(f"""
## Reporte de Partidas ##
Análisis de tiempo:
Media en minutos: {estadisticas['minutos']['media']}
Minimo en minutos: {estadisticas['minutos']['minimo']}
Maximo en minutos: {estadisticas['minutos']['maximo']}
Resultados:
Victorias: {estadisticas['resultado']['victoria']} - {partidas[0][1]}%
Derrotas: {estadisticas['resultado']['derrota']} - {partidas[1][1]}%
Tablas: {estadisticas['resultado']['tablas']} - {partidas[2][1]}%
""")