import time
import heapq
from collections import deque

# 目标状态 - 便于快速查找每个数字的目标位置
GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 0)
# 预计算每个位置的目标坐标
GOAL_POSITIONS = {GOAL_STATE[i]: (i // 4, i % 4) for i in range(16)}

INITIAL_STATE_1 = (1,2,4,8,5,7,11,10,13,15,0,3,14,6,9,12) 
INITIAL_STATE_2 = (14,10,6,0,4,9,1,8,2,3,5,11,12,13,7,15) 
INITIAL_STATE_3 = (5,1,3,4,2,7,8,12,9,6,11,15,0,13,10,14) 
INITIAL_STATE_4 = (6,10,3,15,14,8,7,11,5,1,0,2,13,12,9,4)
INITIAL_STATE_5=(11,3,1,7,4,6,8,2,15,9,10,13,14,12,5,0)
INITIAL_STATE_6=(0,5,15,14,7,9,6,13,1,2,12,10,8,11,4,3)
INITIAL_STATE_7=(2, 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 0)

#输出当前状态
def print_board(state):
    print('-----------')
    for i in range(0, 16, 4):
        print(' '.join(f'{state[i+j]:2d}' for j in range(4)))
    print('-----------')

def get_misplaced_tiles(state):
    """计算当前状态中错位的方块数量"""
    misplaced = 0
    for i, num in enumerate(state):
        if num != 0 and num != GOAL_STATE[i]:  # 跳过空格，并检查是否在正确位置
            misplaced += 1
    return misplaced

#找到空格(0)
def get_blank_position(state):
    return state.index(0)

#获取所有可能的邻居状态
def get_neighbors(state):
    neighbors = []
    blank_idx = get_blank_position(state)
    blank_row, blank_col = blank_idx // 4, blank_idx % 4
    
    # 移动方向：上、下、左、右
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    for dr, dc in directions:
        new_row, new_col = blank_row + dr, blank_col + dc
        
        # 检查是否越界
        if 0 <= new_row < 4 and 0 <= new_col < 4:
            new_idx = new_row * 4 + new_col
            # 创建新状态 - 交换空格和目标位置的值
            new_state = list(state)
            new_state[blank_idx], new_state[new_idx] = new_state[new_idx], new_state[blank_idx]
            neighbors.append(tuple(new_state))
            
    return neighbors

#描述从一个状态到另一个状态的移动方向
def describe_move(prev_state, next_state):
    prev_blank = get_blank_position(prev_state)
    next_blank = get_blank_position(next_state)
    
    # 计算空格的行和列
    prev_row, prev_col = prev_blank // 4, prev_blank % 4
    next_row, next_col = next_blank // 4, next_blank % 4
    
    # 确定移动的数字
    moved_number = prev_state[next_blank]
    
    # 确定移动方向
    if next_row < prev_row:
        direction = "上"
    elif next_row > prev_row:
        direction = "下"
    elif next_col < prev_col:
        direction = "左"
    else:
        direction = "右"
    return f"数字 {moved_number} 向{direction}移动"

def ida_star_search(initial_state):
    """使用IDA*算法解决15数码问题"""
    if initial_state == GOAL_STATE:
        return [initial_state]
    
    # 初始的深度限制为启发式函数值（错位方块数）
    bound = get_misplaced_tiles(initial_state)
    path = [initial_state]
    visited = {}  # 存储访问过的状态
    
    while True:
        # 进行深度受限的搜索
        t = search(path, 0, bound, visited)
        if t == "FOUND":
            return path  # 找到解决方案
        if t == float('inf'):
            return None  # 无解
        bound = t  # 更新深度限制
        visited.clear()  # 清空访问记录，准备下一轮迭代

def search(path, g, bound, visited):
    current_state = path[-1]
    f = g + get_misplaced_tiles(current_state)
    
    if f > bound:
        return f
    if current_state == GOAL_STATE:
        return "FOUND"
    
    min_bound = float('inf')
    for neighbor in get_neighbors(current_state):
        if neighbor in path:
            continue  # 避免回到之前的状态
            
        # 检查是否已访问并有更优路径
        if neighbor in visited and visited[neighbor] <= g + 1:
            continue
            
        # 记录当前路径长度
        visited[neighbor] = g + 1
        
        # 探索这个邻居状态
        path.append(neighbor)
        t = search(path, g + 1, bound, visited)
        if t == "FOUND":
            return "FOUND"
        if t < min_bound:
            min_bound = t
        path.pop()  # 回溯
        
    return min_bound

def parse_input():
    """解析输入的初始状态"""
    state = []
    for _ in range(4):
        row = list(map(int, input().strip().split()))
        state.extend(row)
    return tuple(state)

def is_solvable(state):
    """
    检查15数码问题是否有解
    对于4x4的棋盘：
    - 如果空格在偶数行（从下往上数，第1行是奇数行），且逆序数是奇数，则有解
    - 如果空格在奇数行，且逆序数是偶数，则有解
    - 其他情况无解
    """
    # 计算逆序数
    inversions = 0
    for i in range(len(state)):
        if state[i] == 0:
            continue  # 跳过空格
        for j in range(i+1, len(state)):
            if state[j] == 0:
                continue  # 跳过空格
            if state[i] > state[j]:
                inversions += 1
    
    # 获取空格所在行（从下往上数）
    blank_idx = state.index(0)
    blank_row = 4 - (blank_idx // 4)  # 从下往上数的行号（1-4）
    
    # 判断是否有解
    if blank_row % 2 == 0:  # 空格在偶数行
        return inversions % 2 == 1
    else:  # 空格在奇数行
        return inversions % 2 == 0

def main():
    # 使用自定义的初始状态
    initial_state = INITIAL_STATE_3# 可以修改为任何一个初始状态
    
    print("\n初始状态:")
    print_board(initial_state)
    
    # 检查是否有解
    if not is_solvable(initial_state):
        print("\n此状态无解!")
        return
    
    # 开始计时
    start_time = time.time()
    
    # 使用IDA*算法求解
    solution = ida_star_search(initial_state)
    
    # 结束计时
    end_time = time.time()
    
    # 输出结果
    if solution:
        print(f"\n找到解决方案! 共{len(solution)-1}步")
        for step in range(len(solution)-1):
            print(f"\n步骤 {step+1}:")
            print_board(solution[step+1])
            # 描述这一步的移动
            move_description = describe_move(solution[step], solution[step+1])
            print(move_description)
    else:
        print("\n无法找到解决方案!")
        
    print(f"求解时间: {end_time - start_time:.4f} 秒")

if __name__ == "__main__":
    main()
