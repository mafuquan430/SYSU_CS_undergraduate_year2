from collections import deque
import numpy as np
import matplotlib.pyplot as plt
import time

def bidirectional_search(maze, start, end):
    """
    使用双向BFS搜索迷宫路径
    """
    # 迷宫大小
    height, width = maze.shape
    
    # 四个方向的移动：上、右、下、左
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    
    # 从起点开始的队列和已访问集合
    start_queue = deque([start])
    start_visited = {start: None}
    
    # 从终点开始的队列和已访问集合
    end_queue = deque([end])
    end_visited = {end: None}
    
    # 记录连接点
    intersection = None
    
    while start_queue and end_queue and intersection is None:
        # 从起点BFS一步
        size = len(start_queue)
        for _ in range(size):
            current = start_queue.popleft()
            
            # 检查是否与终点BFS相遇
            if current in end_visited:
                intersection = current
                break
            
            # 探索四个方向
            for dx, dy in directions:
                nx, ny = current[0] + dx, current[1] + dy
                
                # 检查是否越界或是墙或已访问
                if (0 <= nx < height and 0 <= ny < width and 
                    maze[nx, ny] == 0 and (nx, ny) not in start_visited):
                    start_visited[(nx, ny)] = current
                    start_queue.append((nx, ny))
        
        if intersection:
            break
            
        # 从终点BFS一步
        size = len(end_queue)
        for _ in range(size):
            current = end_queue.popleft()
            
            # 检查是否与起点BFS相遇
            if current in start_visited:
                intersection = current
                break
            
            # 探索四个方向
            for dx, dy in directions:
                nx, ny = current[0] + dx, current[1] + dy
                
                # 检查是否越界或是墙或已访问
                if (0 <= nx < height and 0 <= ny < width and 
                    maze[nx, ny] == 0 and (nx, ny) not in end_visited):
                    end_visited[(nx, ny)] = current
                    end_queue.append((nx, ny))
    
    # 如果找到了相交点，重建路径
    if intersection is not None:
        # 重建从起点到相交点的路径
        path_from_start = []
        current = intersection
        while current != start:
            path_from_start.append(current)
            current = start_visited[current]
        path_from_start.append(start)
        path_from_start.reverse()
        
        # 重建从相交点到终点的路径
        path_to_end = []
        current = intersection
        while current != end:
            current = end_visited[current]
            if current != end:  # 避免重复添加终点
                path_to_end.append(current)
        path_to_end.append(end)
        
        # 合并路径
        path = path_from_start + path_to_end
        return path
    
    return None  # 没有找到路径

def visualize_maze_with_path(maze, path=None, start=None, end=None):
    """
    可视化迷宫和路径
    """
    plt.figure(figsize=(10, 10))
    plt.imshow(maze, cmap='binary')
    
    if path:
        path_x, path_y = zip(*path)
        plt.plot(np.array(path_y), np.array(path_x), 'r-', linewidth=2)
    
    if start:
        plt.plot(start[1], start[0], 'go', markersize=10)
    
    if end:
        plt.plot(end[1], end[0], 'bo', markersize=10)
    
    plt.title('Maze with Solution Path')
    plt.grid(False)
    plt.show()

def generate_maze(rows=15, cols=30):
    # 创建一个预定义的迷宫布局
    maze_layout = [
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
    
    # 转换为numpy数组，便于后续处理
    maze_array = np.array(maze_layout)
    
    # 起点和终点
    start = (0, 0)
    end = (rows-1, cols-1)
    
    return maze_array, start, end

def main():
    # 生成迷宫而不是从文件加载
    maze, start, end = generate_maze(15, 30)
    
    # 记录开始时间
    start_time = time.time()
    
    # 找到路径
    path = bidirectional_search(maze, start, end)
    
    # 记录结束时间
    end_time = time.time()
    
    if path:
        print("找到路径！")
        print(f"路径长度: {len(path)}")
        print(f"搜索用时: {end_time - start_time:.6f} 秒")
        
        # 可视化迷宫和路径
        visualize_maze_with_path(maze, path, start, end)
    else:
        print("未找到路径！")

if __name__ == "__main__":
    main()
