import numpy as np
from sklearn.cluster import DBSCAN
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# ======== 한글 폰트 설정 (시각화용) ========
# 사용자의 환경에 맞는 폰트 이름을 지정해야 할 수 있습니다.
# (예: Windows 'Malgun Gothic', Mac 'AppleGothic')
try:
    # Windows
    plt.rc('font', family='Malgun Gothic') 
    plt.rcParams['axes.unicode_minus'] = False # 마이너스 폰트 깨짐 방지
except:
    try:
        # Mac
        plt.rc('font', family='AppleGothic') 
        plt.rcParams['axes.unicode_minus'] = False
    except:
        # 기타 환경 (폰트 설치 필요)
        print("경고: 한글 폰트를 찾을 수 없습니다. 그래프의 라벨이 깨질 수 있습니다.")
# ==========================================


# 1. 데이터 정의
locations = {
    '도서관': (70.0, 185.0),
    '동물생명과학관': (110.0, 108.0),
    '수의과대학': (128.0, 30.0),
    '법학관': (150.0, 188.0),
    '교육과학원': (113.0, 335.0),
    '상허연구관': (163.0, 339.0),
    '경연관': (190.0, 355.0),
    '부동산': (304.0, 300.0),
    '건축관': (323.0, 296.0),
    '인문학관': (305.0, 253.0),
    '신공학관': (365.0, 107.0),
    '이과대학': (426.0, 172.0)
}

# 이름(라벨)과 좌표(데이터) 분리
labels = list(locations.keys())
X = np.array(list(locations.values()))

# 2. DBSCAN 모델 생성 및 실행
# ---
# ** 중요: 파라미터 튜닝이 필요합니다. **
# eps: 이웃으로 간주할 최대 거리 (데이터의 스케일에 따라 조절)
# min_samples: 핵심 포인트(Core point)가 되기 위해 필요한 최소 이웃 수
# ---
# 여기서는 '반경 60 이내에 3개 이상의 점이 모여있으면 클러스터로 간주'하도록 설정했습니다.
dbscan = DBSCAN(eps=60, min_samples=3)
clusters = dbscan.fit_predict(X)

# 3. 결과 출력
print("--- 클러스터링 결과 (cluster_id) ---")
# clusters 배열은 각 데이터 포인트가 속한 클러스터 번호를 나타냅니다.
# -1은 '노이즈(Noise)'로 분류되었음을 의미합니다.
print(clusters)

print("\n--- 위치별 클러스터 할당 ---")
for label, cluster in zip(labels, clusters):
    if cluster == -1:
        print(f"{label.ljust(10)}: 노이즈 (Noise)")
    else:
        print(f"{label.ljust(10)}: 클러스터 {cluster}")

# 4. 시각화
plt.figure(figsize=(12, 9))

# 고유한 클러스터 라벨 (노이즈 -1 포함)
unique_labels = set(clusters)
# 클러스터별로 다른 색상 지정
colors = plt.cm.Spectral(np.linspace(0, 1, len(unique_labels)))

for k, col in zip(unique_labels, colors):
    if k == -1:
        # 노이즈는 검은색(k)으로 표시
        col = [0, 0, 0, 1]

    # 현재 클러스터에 속하는 데이터 포인트만 선택
    class_member_mask = (clusters == k)
    xy = X[class_member_mask]
    
    # 클러스터 이름 설정 (노이즈 또는 클러스터 번호)
    if k == -1:
        cluster_name = '노이즈'
    else:
        cluster_name = f'클러스터 {k}'
        
    plt.scatter(xy[:, 0], xy[:, 1], s=100, c=[col], label=cluster_name, alpha=0.7)

# 각 점에 건물 이름 텍스트 추가
for i, label in enumerate(labels):
    plt.text(X[i, 0] + 2, X[i, 1] + 2, label, fontsize=9)

plt.title('DBSCAN 밀도 기반 클러스터링 결과')
plt.xlabel('X 좌표')
plt.ylabel('Y 좌표')
plt.legend()
plt.grid(True)
plt.show()