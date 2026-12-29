# 11_02 실습 1. 결측 확인하고 결측 제외 통계 내기
#
# 1. CSV에서 진동 열만 불러오세요. 빈칸은 NaN으로 처리하세요.
# 2. 진동값이 누락된 사이클 수를 세세요.
# 3. 결측 건수를 전체 사이클 수로 나누어 결측 비율을 구하세요.
# 4. 결측값을 제외한 나머지 진동값의 평균을 구하세요.
# 5. 결측 건수, 결측 비율, 결측 제외 평균, 일반 평균을 한 줄씩 출력하세요.
#    비율은 소수 둘째 자리, 결측 제외 평균은 소수 셋째 자리까지 표시하세요.
#    두 평균이 어떻게 다른지 확인하세요.
#
# 예상 결과
# 6
# 0.12
# 0.566
# nan
import numpy as np

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.

vib = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(2), encoding="UTF-8"
)
# fail_vib = np.isnan(vib)
# fail_rate = fail_vib.sum() / len(vib)

# print(fail_vib.sum())  # 누락사이클 수
# print(fail_rate)  # 2 결측 비율

# success_vib = float(np.nanmean(vib))
# print(round(success_vib, 3))

# print(np.mean(vib) == np.nanmean(vib))

# rerere

print(np.isnan(vib).sum())
print(np.isnan(vib).mean())
print(np.nanmean(vib))
print(np.mean(vib))

# 11_02 실습 2. IQR로 이상치 찾기
#
# 1. CSV에서 온도 열만 불러오세요.
# 2. 온도의 25백분위수(Q1)와 75백분위수(Q3)를 한 번에 구하세요.
# 3. 사분위범위(IQR)는 Q3에서 Q1을 뺀 값입니다. Q3에 IQR의 1.5배를 더해 상한을 구하세요.
# 4. 상한을 초과한 온도만 측정 순서대로 골라내세요. 같은 값도 측정 횟수만큼 남기세요.
# 5. 상한, 상한을 초과한 온도 배열, 해당 건수를 차례로 출력하세요.
#    상한은 출력할 때만 소수 둘째 자리까지 반올림하세요.
#
# 예상 결과
# 37.5
# [38.9 57.8 57.8 57.8 57.9]
# 5

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.

temp = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(1), encoding="UTF-8"
)

q1, q3 = np.percentile(temp, [25, 75])
iqr = q3 - q1
upper = q3 + 1.5 * iqr
is_high = temp > upper
print(temp[is_high])
print(is_high.sum())


# 11_02 실습 3. z-score로 이상 시점 찾기
#
# 1. CSV에서 시점과 온도 열을 불러오세요.
# 2. 전체 온도의 평균과 표준편차를 구하세요.
# 3. 각 온도에서 평균을 뺀 값을 표준편차로 나누어 z-score를 구하세요.
# 4. z-score의 절댓값이 2를 초과하는 사이클 번호를 출력하세요.
# 5. 전체 z-score의 절댓값 중 가장 큰 값을 소수 둘째 자리까지 출력하세요.
#
# 예상 결과
# [47 48 49 50]
# 3.39

file_path = "data/11_hydraulic_cooler.csv"
time = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(0), encoding="UTF-8"
)
temp = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(1), encoding="UTF-8"
)
temp_mean = np.nanmean(temp)
temp_std = np.std(temp)

z = (temp - temp_mean) / temp_std
print(temp[np.abs(z) > 0])
print(temp_mean, temp_std)


# 11_02 실습 4. 3시그마 경보 판정하기
#
# 1. CSV에서 시점과 온도 열을 불러오세요.
# 2. 전체 온도의 평균과 표준편차를 구하세요.
# 3. 평균에 표준편차의 3배를 더해 3시그마 상한을 구하세요.
# 4. 온도가 상한을 초과한 사이클 번호를 찾으세요.
# 5. 상한은 소수 둘째 자리까지 출력하고 다음 줄에 사이클 번호를 출력하세요.
#    실습 3에서 찾은 사이클과 비교하세요.
#
# 예상 결과
# 55.58
# [47 48 49 50]

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.

file_path = "data/11_hydraulic_cooler.csv"
time = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(0), encoding="UTF-8"
)
temp = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(1), encoding="UTF-8"
)

temp_mean = np.nanmean(temp)
temp_std = np.std(temp)


# 11_02 실습 5. 센서 간 상관관계 확인하기
#
# 1. CSV에서 온도와 냉각효율 열을 불러오세요.
# 2. 두 센서의 측정값으로 피어슨 상관계수 행렬을 구하세요.
# 3. 행렬에서 온도와 냉각효율 사이의 상관계수 하나를 꺼내세요.
# 4. 상관계수를 소수 둘째 자리까지 출력하세요.
# 5. 부호와 절댓값을 바탕으로 두 센서 사이의 선형 관계가 어느 방향으로 얼마나 강한지 설명하세요.
#
# 예상 결과
# -0.99

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.
temp = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(1), encoding="UTF-8"
)
cooling_eff = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(3), encoding="UTF-8"
)
temp_cooling = float(np.corrcoef(temp, cooling_eff)[0, 1])  # 2. 상관계수
print(round(temp_cooling, 2))


# 11_02 실습 6. 센서별 통계 한 번에 구하기
#
# 1. CSV에서 온도, 진동, 냉각효율, 냉각출력 열을 불러오세요.
# 2. 위 순서대로 센서별 배열을 쌓아 형태를 출력하세요. 행은 센서, 열은 시점입니다.
# 3. 센서별로 결측값을 제외한 평균을 한 번에 구하세요.
# 4. 같은 방향으로 결측값을 제외한 표준편차도 한 번에 구하세요.
# 5. 평균과 표준편차를 소수 첫째 자리까지 반올림해 한 줄씩 출력하세요.
#    두 배열에 각각 센서 4개의 결과가 담겼는지 확인하세요.
#
# 예상 결과
# (4, 50)
# [37.7  0.6 44.7 57.7]
# [6.  0.1 7.6 1.6]

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.
temp = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(1), encoding="UTF-8"
)
vib = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(2), encoding="UTF-8"
)
cooling_eff = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(3), encoding="UTF-8"
)
cooling_capa = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(4), encoding="UTF-8"
)

cooler = np.stack([temp, vib, cooling_eff, cooling_capa])  # 2
print(cooler.shape)

cooler_mean = np.nanmean(cooler, axis=1)  # 3
cooler_std = np.nanstd(cooler, axis=1)  # 4
print(np.round(cooler_mean, 1))
print(np.round(cooler_std, 1))


# 11_02 실습 7. 변화 시작 시점 찾기
#
# 1. CSV에서 시점과 온도 열을 불러오세요.
# 2. 전체 온도의 평균을 구하세요.
# 3. 각 온도에서 전체 평균을 뺀 뒤, 이 편차를 첫 사이클부터 순서대로 누적해 더하세요.
# 4. 누적합이 가장 작은 사이클의 번호와 누적합을 한 줄에 출력하세요.
#    누적합은 소수 첫째 자리까지 표시하세요.
# 5. 누적합 최저점 바로 다음 사이클을 온도 상승의 시작 후보로 보세요.
#    이 후보와 실습 3, 4에서 처음 경보가 발생한 사이클을 비교하세요.
#
# 예상 결과
# 45 -81.7
#
# 비교할 시점은 누적합 최저점 45번, 변화 시작 후보 46번, 첫 경보 47번입니다.

file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.

time = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(0), encoding="UTF-8"
)
temp = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(1), encoding="UTF-8"
)

temp_mean = np.nanmean(temp)  # 2

temp_minus_mean = temp - temp_mean  # 3 편차
temp_cumsum = np.cumsum(temp_minus_mean)  # 3 누적합
min_idx = np.argmin(temp_cumsum)
print(int(time[min_idx]), round(temp_cumsum[min_idx], 1))


# 11_02 실습 8. 종합 이상 점수로 정비 우선순위 정하기
#
# 1. CSV에서 시점, 온도, 냉각효율, 상태 열을 불러오세요. 상태 0은 정상, 1은 고장 임박입니다.
# 2. 온도와 냉각효율의 z-score를 센서별로 구하고 각각 절댓값을 취하세요.
# 3. 같은 시점의 두 절댓값을 더해 종합 이상 점수를 구하세요.
#    최고 점수의 사이클 번호와 점수를 출력하세요. 점수는 소수 둘째 자리까지 표시하세요.
# 4. 온도가 높은 순으로 상위 3개 사이클 번호를 출력하세요.
#    온도가 같으면 더 최근의 사이클을 우선하세요.
# 5. 상태가 1인 사이클 번호를 시간순으로 출력하세요. 최고 점수를 받은 사이클과
#    온도 상위 3개 사이클이 각각 이 구간에 포함되는지 확인하세요.
#
# 예상 결과
# 50 6.77
# [50 49 48]
# [47 48 49 50]
print("실습 8")
file_path = "data/11_hydraulic_cooler.csv"

# 이 아래에 풀이를 작성하세요.
time = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(0), encoding="UTF-8"
)
temp = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(1), encoding="UTF-8"
)
cooling_eff = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(3), encoding="UTF-8"
)
status = np.genfromtxt(
    file_path, delimiter=",", skip_header=1, usecols=(5), encoding="UTF-8"
)

z_temp = (temp - np.mean(temp)) / np.std(temp)
z_eff = (cooling_eff - np.mean(cooling_eff)) / np.std(cooling_eff)

ztemp_abs = np.abs(z_temp)
zeff_abs = np.abs(z_eff)
score = ztemp_abs + zeff_abs  # 종합 이상 점수

max_idx = np.argmax(score)
print(time[max_idx], round(score[max_idx], 2))  # 최고 점수

temp_order = np.argsort(temp, kind="stable")[::-1]
temp_top = time[temp_order[:3]].astype(int)  # 이 줄은 모르는게 많고 이해도 잘 안감
print(temp_top)

status_1 = time[status == 1].astype(int)
print(status_1)

print(np.isin(time[max_idx], status_1), np.isin(temp_top, status_1))
