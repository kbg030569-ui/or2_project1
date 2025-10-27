import numpy as np
import itertools

# 1. 데이터 정의 (거리 행렬 기반)
labels = [
    '도서관', '신공학관', '생명과학관', '수의과대학', 
    '이과대학', '법학관', '부동산', '정치관'
]

dist_matrix = np.array([
    [0, 984, 543, 434, 1100, 959, 959, 875],  # 0: 도서관
    [984, 0, 753, 624, 121, 537, 405, 583],  # 1: 신공학관
    [543, 753, 0, 245, 742, 216, 580, 496],  # 2: 생명과학관
    [434, 624, 245, 0, 745, 297, 661, 577],  # 3: 수의과대학
    [1100, 121, 742, 745, 0, 526, 394, 572],  # 4: 이과대학
    [959, 537, 216, 297, 526, 0, 364, 280],  # 5: 법학관
    [959, 405, 580, 661, 394, 364, 0, 267],  # 6: 부동산
    [875, 583, 496, 577, 572, 280, 267, 0]   # 7: 정치관
])

# 2. TSP 설정
start_node_index = 0  # 시작 노드: '도서관' (인덱스 0)
num_nodes = len(labels)

# 도서관을 제외한 나머지 노드들의 인덱스
nodes_to_visit = list(range(num_nodes))
nodes_to_visit.remove(start_node_index) # [1, 2, 3, 4, 5, 6, 7]

# 3. 모든 순열(경로) 생성
# 7개 노드에 대한 모든 순열을 생성 (7! = 5040개)
all_permutations = itertools.permutations(nodes_to_visit)

# 4. 최단 거리 계산
min_distance = float('inf')  # 최소 거리를 무한대로 초기화
shortest_path_indices = []   # 최단 경로를 저장할 리스트

for path in all_permutations:
    current_distance = 0
    
    # (0) 시작 노드(도서관)에서 첫 번째 방문 노드로의 거리
    current_node = start_node_index
    first_node = path[0]
    current_distance += dist_matrix[current_node][first_node]
    current_node = first_node

    # (1) 중간 노드들 순회
    for i in range(len(path) - 1):
        next_node = path[i+1]
        current_distance += dist_matrix[current_node][next_node]
        current_node = next_node
        
    # (2) 마지막 노드에서 다시 시작 노드(도서관)로 복귀하는 거리
    current_distance += dist_matrix[current_node][start_node_index]
    
    # (3) 최소 거리 갱신
    if current_distance < min_distance:
        min_distance = current_distance
        # 전체 경로 저장 (시작점 + 순회경로 + 복귀점)
        shortest_path_indices = [start_node_index] + list(path) + [start_node_index]

# 5. 결과 출력
# 인덱스 경로를 실제 장소 이름으로 변환
shortest_path_labels = [labels[i] for i in shortest_path_indices]

print(f"--- TSP 최단 거리 탐색 결과 ---")
print(f"시작 노드: {labels[start_node_index]}")
print(f"\n최단 거리: {min_distance}")
print(f"\n최단 경로:")
print(" -> ".join(shortest_path_labels))