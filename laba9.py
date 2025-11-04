from collections import deque

import numpy as np
import random as rd

def generator_smezh(razm):
    matr_sm = np.matrix(np.array([abs(rd.randint(-1000, 1000))%2 for _ in range(razm) for _ in range(razm)]).reshape(razm, razm))

    for i in range(razm):
        matr_sm[i, i] = 0
        for j in range(razm):
            if i<=j:
                matr_sm[i,j] = matr_sm[j, i]

    print(matr_sm)
    return matr_sm.tolist()


def matrix_to_adj_list(matrix):
    """Функциональный стиль преобразования"""
    return [
        [j for j in range(len(matrix)) if matrix[i][j] != 0]
        for i in range(len(matrix))
    ]
def bfs_1(matrix, start, end):



    n = len(matrix)          
    visited = set()
    queue = deque([start])   

    visited.add(start)



    if start == end:
        return 0
    
    visited = set([start])
    parent = {}  # словарь для хранения родительских вершин
    queue = deque([start])
    
    while queue:
        current = queue.popleft()



        vertex = queue.popleft()
        
        # Проверяем всех соседей текущей вершины
        for neighbor in range(n):
            # Если есть ребро и вершина не посещена
            if matrix[vertex][neighbor] == 1 and neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

            if neighbor == end:
                    # Восстанавливаем путь
                    path = []
                    node = end
                    while node != start:
                        path.append(node)
                        node = parent[node]
                    path.append(start)
                    return path[::-1] 
    
    return None


def bfs_2(adj_list, start, end):
    n = len(adj_list)
    visited = set()
    queue = deque([start])

    parent = {}
    visited.add(start)

    while queue:
        current = queue.popleft()



        vertex = queue.popleft()
        
        # Проверяем всех соседей текущей вершины
        for neighbor in range(n):
            # Если есть ребро и вершина не посещена
            if adj_list[vertex][neighbor] == 1 and neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

            if neighbor == end:
                    # Восстанавливаем путь
                    path = []
                    node = end
                    while node != start:
                        path.append(node)
                        node = parent[node]
                    path.append(start)
                    return path[::-1] 
    
    return None