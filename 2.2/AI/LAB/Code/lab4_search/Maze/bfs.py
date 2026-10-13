from collections import deque
import random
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
    
    def solve_bfs(self):
        """Solve the maze using BFS algorithm"""
        if not self.start or not self.end:
            print("Maze doesn't have start or end point!")
            return None
        
        # Four directions: up, right, down, left
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        
        # Initialize queue, visited set and parent dictionary
        queue = deque([self.start])
        visited = {self.start}
        parent = {self.start: None}
        
        start_time = time.time()
        
        while queue:
            current = queue.popleft()
            row, col = current
            
            # If the end is reached
            if current == self.end:
                end_time = time.time()
                # Backtrack the path
                path = []
                while current:
                    path.append(current)
                    current = parent[current]
                path.reverse()
                print(f"Search complete! Time: {end_time - start_time:.4f} seconds")
                print(f"Path length: {len(path)}")
                return path
            
            # Try all four directions
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                
                # Check if within boundaries
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    next_pos = (nr, nc)
                    # Check if passable and not visited
                    cell = self.maze[nr][nc]
                    if (cell == 0 or cell == 'E') and next_pos not in visited:
                        queue.append(next_pos)
                        visited.add(next_pos)
                        parent[next_pos] = current
        
        end_time = time.time()
        print(f"Search complete, no solution! Time: {end_time - start_time:.4f} seconds")
        return None

def main():
    # Create maze instance
    maze = Maze(15, 30)
    
    # Use a fixed maze
    maze.generate_random_maze()
    
    
    print("\nSolving maze with BFS:")
    path = maze.solve_bfs()
    
    if path:
        print("\nSolution:")
        maze.print_maze(path)
    else:
        print("\nNo solution found!")

if __name__ == "__main__":
    main()
