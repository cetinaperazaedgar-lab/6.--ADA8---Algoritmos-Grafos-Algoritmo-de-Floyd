def floyd(matrix):
    n = len(matrix)
    dist = [row[:] for row in matrix]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist

INF = 9999
matriz = [
    [0,   3,   INF, 7],
    [8,   0,   2,   INF],
    [5, INF,   0,   1],
    [2, INF, INF,   0]
]

resultado = floyd(matriz)
for fila in resultado:
    print(fila)