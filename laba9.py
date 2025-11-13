from collections import deque
import numpy as np
import random as rd


from lab3 import Stack

def generator_smezh(razm):
    matr_sm = np.matrix(np.array([abs(rd.randint(-1000, 1000)) % 2 for _ in range(razm * razm)]).reshape(razm, razm))

    for i in range(razm):
        matr_sm[i, i] = 0
        for j in range(razm):
            if i <= j:
                matr_sm[i, j] = matr_sm[j, i]

    print("Матрица смежности:")
    print(matr_sm)
    return matr_sm.tolist()

def matrix_to_adj_list(matrix):
    return [
        [j for j in range(len(matrix)) if matrix[i][j] != 0]
        for i in range(len(matrix))
    ]

def bfs_1(matrix, start, end):
    n = len(matrix)
    
    if start == end:
        return [start]
    
    visited = set([start])
    parent = {}  # словарь для хранения родительских вершин
    queue = deque([start])
    
    while queue:
        current = queue.popleft()
        
        # Проверяем всех соседей текущей вершины
        for neighbor in range(n):
            # Если есть ребро и вершина не посещена
            if matrix[current][neighbor] == 1 and neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)
                
                # Если достигли конечной вершины
                if neighbor == end:
                    # Восстанавливаем путь
                    path = []
                    node = end
                    while node != start:
                        path.append(node)
                        node = parent[node]
                    path.append(start)
                    return path[::-1], len(path) 
    
    return None  

def bfs_2(adj_list, start, end):
    n = len(adj_list)
    
    if start == end:
        return [start]
    
    visited = set([start])
    parent = {}  
    queue = deque([start])
    
    while queue:
        current = queue.popleft()
        
        for neighbor in adj_list[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)
                
                
                if neighbor == end:
                    
                    path = []
                    node = end
                    while node != start:
                        path.append(node)
                        node = parent[node]
                    path.append(start)
                    return path[::-1], len(path)  
    
    return None  

def bfs_distance(adj_list, start):
    n = len(adj_list)
    distances = [-1] * n  
    distances[start] = 0
    queue = deque([start])
    
    while queue:
        current = queue.popleft()
        
        for neighbor in adj_list[current]:
            if distances[neighbor] == -1:  
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)
    
    return distances

def dfs_distance(adj_list, start):
    n = len(adj_list)
    distances = [-1] * n  
    distances[start] = 0
    stack = Stack()

    stack.push(start)
    
    while not stack.is_empty():
        current = stack.pop()
        
        for neighbor in adj_list[current]:
            if distances[neighbor] == -1:  # если вершина еще не посещена
                distances[neighbor] = distances[current] + 1
                stack.push(neighbor)
    
    return distances


# def dfs_distance_recursive(adj_list, start):
#     n = len(adj_list)
#     distances = [-1] * n
    
#     def dfs(current, dist):
#         distances[current] = dist
#         for neighbor in adj_list[current]:
#             if distances[neighbor] == -1:
#                 dfs(neighbor, dist + 1)
    
#     dfs(start, 0)
#     return distances


# Пример использования
if __name__ == "__main__":
    # Генерируем граф
    size = int(input("Введите количество вершин в графе:"))
    matrix = generator_smezh(size)
    adj_list = matrix_to_adj_list(matrix)
    
    print("\nСписок смежности:")
    for i, neighbors in enumerate(adj_list):
        print(f"Вершина {i}: {neighbors}")
    
    start = int(input("Введите вершину с которой хотите начать: "))
    # end =  int(input("Введите конечную вершину: "))
    
    # path1, rast_1 = bfs_1(matrix, start, end)
    # print(f"по матрице смежности: {path1}")
    
    # path2, rast_2 = bfs_2(adj_list, start, end)
    # print(f"по списку смежности: {path2}")
    
    # Находим расстояния до всех вершин
    distances = bfs_distance(adj_list, start)
    print(f"\nРасстояния от вершины {start}: {distances}")

    distances = dfs_distance(adj_list, start)
    print(f"\nРасстояния от вершины {start}: {distances}")

    # distances = dfs_distance_recursive(adj_list, start)
    # print(f"\nРасстояния от вершины {start}: {distances}")