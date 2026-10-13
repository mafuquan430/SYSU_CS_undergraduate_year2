import time

class Maze:
    def __init__(self, rows=15, cols=30):
        self.rows = rows
        self.cols = cols
        self.maze = [[0 for _ in range(cols)] for _ in range(rows)]
        self.start = None
        self.end = None
        
    def generate_random_maze(self, wall_percentage=0.3):
        """Generate a fixed maze layout"""
        # Create a predefined maze layout
        self.maze = [
            [0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0],
            [0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
            [1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0],
            [0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0],
            [0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0],
            [0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0],
            [0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0],
            [0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0],
            [1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0],
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0],
            [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0]
        ]
        
        # Set start and end positions
        self.maze[0][0] = 'S'
        self.maze[14][29] = 'E'
        
        self.start = (0, 0)
        self.end = (14, 29)
        
    def create_custom_maze(self, layout):
        """Create maze from predefined layout"""
        self.maze = layout
        for i in range(self.rows):
            for j in range(self.cols):
                if self.maze[i][j] == 'S':
                    self.start = (i, j)
                elif self.maze[i][j] == 'E':
                    self.end = (i, j)
    
    def print_maze(self, path=None):
        """Print the maze"""
        for i in range(self.rows):
            for j in range(self.cols):
                if path and (i, j) in path and self.maze[i][j] != 'S' and self.maze[i][j] != 'E':
                    print('*', end=' ')  # Path marked with *
                else:
                    print(self.maze[i][j], end=' ')
            print()
            
    def heuristic(self, current):
        """Manhattan distance heuristic for IDA*"""
        return abs(current[0] - self.end[0]) + abs(current[1] - self.end[1])
            
    def dfs(self, current, path, visited, bound):
        """Depth first search with a bound for IDA*"""
        row, col = current
        f = len(path) + self.heuristic(current)
        
        # If f exceeds bound, return f as the new minimum bound
        if f > bound:
            return f
        
        # If the end is reached
        if current == self.end:
            path.append(current)
            return True
        
        min_bound = float('inf')
        
        # Four directions: up, right, down, left
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        
        for dr, dc in directions:
            nr, nc = row + dr, col + dc
            
            # Check if within boundaries
            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                next_pos = (nr, nc)
                # Check if passable and not visited
                cell = self.maze[nr][nc]
                if (cell == 0 or cell == 'E') and next_pos not in visited:
                    visited.add(next_pos)
                    path.append(current)
                    
                    result = self.dfs(next_pos, path, visited, bound)
                    
                    if result is True:
                        return True
                    if isinstance(result, (int, float)):
                        min_bound = min(min_bound, result)
                    
                    path.pop()
                    visited.remove(next_pos)
        
        return min_bound
    
    def solve_ida(self):
        """Solve the maze using IDA* algorithm"""
        if not self.start or not self.end:
            print("Maze doesn't have start or end point!")
            return None
        
        start_time = time.time()
        
        bound = self.heuristic(self.start)
        path = []
        
        while True:
            visited = {self.start}
            result = self.dfs(self.start, path, visited, bound)
            
            if result is True:
                end_time = time.time()
                print(f"Search complete! Time: {end_time - start_time:.4f} seconds")
                print(f"Path length: {len(path)}")
                return path
            
            if result == float('inf'):
                end_time = time.time()
                print(f"Search complete, no solution! Time: {end_time - start_time:.4f} seconds")
                return None
                
            bound = result

def main():
    # Create maze instance
    maze = Maze(15, 30)
    
    # Use a fixed maze
    maze.generate_random_maze()
    
    print("\nSolving maze with IDA*:")
    path = maze.solve_ida()
    
    if path:
        print("\nSolution:")
        maze.print_maze(path)
    else:
        print("\nNo solution found!")

if __name__ == "__main__":
    main()
