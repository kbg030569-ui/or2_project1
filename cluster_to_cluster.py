import numpy as np
import itertools
from scipy.spatial.distance import cdist # 유클리드 거리

# 1. 전체 12개 장소 데이터 정의
all_locations = {
    '도서관': (70.0, 185.0), '동물생명과학관': (110.0, 108.0),
    '수의과대학': (128.0, 30.0), '법학관': (150.0, 188.0), 
    '교육과학원': (113.0, 335.0), '상허연구관': (163.0, 339.0),
    '경연관': (190.0, 355.0), '부동산': (304.0, 300.0),
    '건축관': (323.0, 296.0), '인문학관': (305.0, 253.0),
    '신공학관': (365.0, 107.0), '이과대학': (426.0, 172.0) 
}

# 2. 방문할 8개 장소 목록 (그룹 순서대로 정렬)
start_label = '이과대학'
cluster_1_labels = ['부동산', '건축관', '인문학관'] # 클러스터 1
cluster_0_labels = ['교육과학원', '상허연구관', '경연관'] # 클러스터 0
end_label = '법학관'

# 계산을 위해 8개 장소 목록을 하나로 합침
target_labels = [start_label] + cluster_1_labels + cluster_0_labels + [end_label]

# 3. 8개 장소의 좌표만 추출
target_coords = [all_locations[label] for label in target_labels]
X_target = np.array(target_coords)

# 4. ★ 8x8 '직선' 거리 행렬 계산 ('중복 불허')
# (8개 장소 간의 유클리드 거리)
dist_matrix_8x8 = cdist(X_target, X_target, 'euclidean')

# 5. ★ 제약 조건 없음 ★
# '교육과학원' <-> '법학관' 경로를 허용하므로 아무것도 하지 않음
print("[알림] 제약 조건 없음. '교육과학원' <-> '법학관' 직접 경로 허용.")

# 6. 고정된 그룹 순서 내에서의 순열 생성
# (인덱스 기준으로 순열을 만듦)
start_idx = 0  # '이과대학' (인덱스 0)
c1_indices = [1, 2, 3] # 클러스터 1의 인덱스
c0_indices = [4, 5, 6] # 클러스터 0의 인덱스
end_idx = 7    # '법학관' (인덱스 7)

c1_permutations = list(itertools.permutations(c1_indices)) # 6개
c0_permutations = list(itertools.permutations(c0_indices)) # 6개

# 7. 최단 거리 계산 (총 6 * 6 = 36개 경로 비교)
min_distance = float('inf')
shortest_path_indices = []

for p1 in c1_permutations:
    for p0 in c0_permutations:
        
        # '이과대학' -> (C1 순열) -> (C0 순열) -> '법학관'
        current_path = [start_idx] + list(p1) + list(p0) + [end_idx]
        current_distance = 0
        
        # '직선' 거리 행렬(dist_matrix_8x8)을 사용하여 거리 계산
        for i in range(len(current_path) - 1):
            idx1 = current_path[i]
            idx2 = current_path[i+1]
            current_distance += dist_matrix_8x8[idx1][idx2]
            
        # 최소값 갱신
        if current_distance < min_distance:
            min_distance = current_distance
            shortest_path_indices = current_path

# 8. 최종 결과 및 연결 지점 출력
shortest_path_labels = [target_labels[i] for i in shortest_path_indices]

print(f"\n--- '중복 불허', 고정 그룹 순서 최단 경로 ---")
print(f"방문 순서: [이과대학] -> [클러스터 1 (3곳)] -> [클러스터 0 (3곳)] -> [법학관]")
print(f"\n최단 거리: {min_distance:.2f}")

print(f"\n--- 1. 전체 최단 경로 ---")
print(" -> ".join(shortest_path_labels))

if shortest_path_labels:
    c1_entry = shortest_path_labels[1]
    c1_exit = shortest_path_labels[3]
    c0_entry = shortest_path_labels[4]
    c0_exit = shortest_path_labels[6]
    
    print(f"\n--- 2. 최적의 연결 지점 ---")
    print(f"시작 -> C1 진입:  {start_label} -> {c1_entry}")
    print(f"C1 -> C0 연결:    {c1_exit} -> {c0_entry}")
    print(f"C0 -> 종료:      {c0_exit} -> {end_label}")
else:
    print("\n경로를 찾을 수 없습니다.")