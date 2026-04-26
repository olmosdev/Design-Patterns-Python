def count_islands(grid):
    if not grid:
        return 0
    
    rows = len(grid)
    cols = len(grid[0])
    island_count = 0

    # Step 1: Define the 8 possible directions (including diagonals)
    # This replaces having 8 different 'if' statements
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]

    def sink_island(r, c):
        """Recursive function to mark all connected land as visited."""
        # Boundary check and color check
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
            return
        
        # 'Sink' the pixel by changing it to 0 so we don't visit it again
        grid[r][c] = 0
        
        # Explore all 8 neighbors using our directions list
        for dr, dc in directions:
            sink_island(r + dr, c + dc)

    # Step 2: Traverse the entire grid
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                # We found a new island!
                island_count += 1
                # Sink it entirely before moving on
                sink_island(r, c)
                
    return island_count

# --- Example from your description ---
matrix = [
  [0,0,0,0,0,0,0,0,0,0],
  [0,0,1,1,0,0,0,0,0,0],
  [0,0,1,1,0,0,0,0,0,0],
  [0,0,0,0,0,0,0,0,1,0],
  [0,0,0,0,0,1,1,1,0,0],
  [0,0,0,0,0,0,0,0,0,0],
]

print(f"Número de islas detectadas: {count_islands(matrix)}") # Output: 2