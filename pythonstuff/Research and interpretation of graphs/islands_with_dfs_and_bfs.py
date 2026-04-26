import time
from collections import deque

# Configuración del mapa (1: Tierra, 0: Agua)
MAPA = [
    [1, 1, 0, 0, 1],
    [0, 0, 0, 0, 1],
    [0, 1, 1, 0, 0],
    [0, 1, 0, 0, 1],
    [0, 0, 0, 1, 1]
]

def obtener_vecinos(grid, r, c):
    rows, cols = len(grid), len(grid[0])
    vecinos = []
    
    for dr, dc in [(0,1),(1,0),(0,-1),(-1,0)]:
        nr, nc = r + dr, c + dc
        
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
            vecinos.append((nr,nc))
            
    return vecinos


def dibujar_mapa(grid, visitados_actuales, titulo):
    print(f"\n--- {titulo} ---")
    
    for r in range(len(grid)):
        fila_str = ""
        
        for c in range(len(grid[0])):
            if (r,c) in visitados_actuales:
                fila_str += f"\033[92m {visitados_actuales.index((r,c))} \033[0m"
            elif grid[r][c] == 1:
                fila_str += " █ "
            else:
                fila_str += " · "
                
        print(fila_str)
        
    print("-"*20)


def resolver_islas(metodo="BFS"):
    
    rows, cols = len(MAPA), len(MAPA[0])
    visitados_globales = set()
    
    total_islas = 0
    
    print(f"\n🚀 INICIANDO EXPLORACIÓN CON {metodo}")
    print("Leyenda: █ = Tierra, · = Agua, Números = Orden de visita en la isla actual")
    
    
    for r in range(rows):
        for c in range(cols):
            
            if MAPA[r][c] == 1 and (r,c) not in visitados_globales:
                
                total_islas += 1
                orden_isla = []
                
                contenedor = deque([(r,c)]) if metodo=="BFS" else [(r,c)]
                visitados_globales.add((r,c))
                
                
                while contenedor:
                    
                    curr = contenedor.popleft() if metodo=="BFS" else contenedor.pop()
                    
                    orden_isla.append(curr)
                    
                    dibujar_mapa(MAPA, orden_isla, f"Isla #{total_islas} - Paso {len(orden_isla)}")
                    
                    time.sleep(0.3)
                    
                    
                    for vecino in obtener_vecinos(MAPA, curr[0], curr[1]):
                        
                        if vecino not in visitados_globales:
                            
                            visitados_globales.add(vecino)
                            
                            if metodo=="BFS":
                                contenedor.append(vecino)
                            else:
                                contenedor.append(vecino)
                
                
                print(f"✅ Isla #{total_islas} completada. Tamaño: {len(orden_isla)}")
    
    
    print(f"\nRESUMEN FINAL: Se encontraron {total_islas} islas independientes.")



# --- EJECUCIÓN ---

resolver_islas("DFS")

# también puedes probar
# resolver_islas("DFS")