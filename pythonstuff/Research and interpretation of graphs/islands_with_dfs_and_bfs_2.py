import time
from collections import deque

# Configuración del mapa (1: Tierra, 0: Agua)
MAPA = [
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,1,1,0,1,1,0,0,0],
    [0,0,1,1,1,1,1,0,0,0],
    [0,0,1,1,0,1,0,0,0,0],
    [0,0,1,1,1,1,0,0,0,0],
    [0,0,0,0,0,0,0,0,1,0],
    [0,0,0,0,0,1,1,1,0,0],
    [0,0,0,0,0,0,0,0,0,0],
]

directions = [
    (-1,-1), (-1,0), (-1,1),
    (0,-1),          (0,1),
    (1,-1),  (1,0),  (1,1)
]


def obtener_vecinos(grid, r, c):
    rows, cols = len(grid), len(grid[0])
    vecinos = []

    for dr, dc in directions:
        nr, nc = r + dr, c + dc

        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
            vecinos.append((nr, nc))

    return vecinos


def dibujar_mapa(grid, visitados_actuales, titulo, transicion=None):

    rows, cols = len(grid), len(grid[0])

    print(f"\n--- {titulo} ---")

    # Encabezado de columnas
    print("    ", end="")
    for c in range(cols):
        print(f"{c:2}", end=" ")
    print()

    for r in range(rows):

        # Índice de fila
        print(f"{r:2} |", end=" ")

        for c in range(cols):

            if (r,c) in visitados_actuales:
                idx = visitados_actuales.index((r,c))
                print(f"\033[92m{idx:2}\033[0m", end=" ")

            elif grid[r][c] == 1:
                print(" █", end=" ")

            else:
                print(" ·", end=" ")

        print()

    print("-" * (cols*3 + 5))

    if transicion:
        print(f"Transición: {transicion[0]} → {transicion[1]}")


def resolver_islas(metodo="BFS"):

    rows, cols = len(MAPA), len(MAPA[0])
    visitados_globales = set()

    total_islas = 0

    print(f"\n🚀 INICIANDO EXPLORACIÓN CON {metodo}")
    print("Leyenda: █ = Tierra, · = Agua, Números = Orden de visita")

    for r in range(rows):
        for c in range(cols):

            if MAPA[r][c] == 1 and (r,c) not in visitados_globales:

                total_islas += 1
                orden_isla = []

                contenedor = deque([(r,c)]) if metodo=="BFS" else [(r,c)]
                visitados_globales.add((r,c))

                ultima_transicion = None

                while contenedor:

                    curr = contenedor.popleft() if metodo=="BFS" else contenedor.pop()

                    orden_isla.append(curr)

                    dibujar_mapa(
                        MAPA,
                        orden_isla,
                        f"Isla #{total_islas} - Paso {len(orden_isla)}",
                        ultima_transicion
                    )

                    time.sleep(0.3)

                    for vecino in obtener_vecinos(MAPA, curr[0], curr[1]):

                        if vecino not in visitados_globales:

                            visitados_globales.add(vecino)

                            ultima_transicion = (curr, vecino)

                            if metodo=="BFS":
                                contenedor.append(vecino)
                            else:
                                contenedor.append(vecino)

                print(f"✅ Isla #{total_islas} completada. Tamaño: {len(orden_isla)}")

    print(f"\nRESUMEN FINAL: Se encontraron {total_islas} islas independientes.")



resolver_islas("DFS")
resolver_islas("BFS")