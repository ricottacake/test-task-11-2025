
from collections import deque

def solver(matrix):
    
    grid = [row[:] for row in matrix] 
    
    M = len(grid)
    N = len(grid[0])
    count = 0
    
    def bfs(start_i, start_j):
        queue = deque([(start_i, start_j)])
        grid[start_i][start_j] = 0
        
        while queue:
            i, j = queue.popleft()
            for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                ni, nj = i + di, j + dj
                if 0 <= ni < M and 0 <= nj < N and grid[ni][nj] == 1:
                    grid[ni][nj] = 0
                    queue.append((ni, nj))
    
    for i in range(M):
        for j in range(N):
            if grid[i][j] == 1:
                bfs(i, j)
                count += 1
    
    return count


if __name__ == '__main__':
    
    case_1 = [[0,1,0],[0,0,0],[0,1,1]]
    case_2 = [[0,0,0,1],[0,0,1,0],[0,1,0,0]]
    case_3 = [[0,0,0,1],[0,0,1,1],[0,1,0,1]]
    
    result_case_1 = solver(case_1)
    result_case_2 = solver(case_2)
    result_case_3 = solver(case_3)
    
    print(f"Case 1 result: {result_case_1}")
    print(f"Case 2 result: {result_case_2}")
    print(f"Case 3 result: {result_case_3}")