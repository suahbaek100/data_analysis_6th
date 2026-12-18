# ? 02_01~06_02 종합 실습  |  문제 1. 작업 지연 설비 찾기  ★★★☆☆

# * 다음 교대조에 점검을 요청할 설비는 무엇일까요?
# * 작업 시간이 20.8초를 넘으면 지연으로 봅니다. 정확히 20.8초면 지연이 아닙니다.
# * 같은 설비에서 지연이 2회 이상 발생하면 점검을 요청합니다. 연속일 필요는 없습니다.

# * 첫째 줄에는 설비 ID를 키로, 지연 횟수를 값으로 하는 딕셔너리를 출력하세요.
# * 지연이 0회인 설비도 포함하세요. 딕셔너리의 키 순서는 자유입니다.
# * 둘째 줄에는 이 딕셔너리에서 고른 점검 대상 ID를 오름차순 리스트로 출력하세요.

"""
[주어진 데이터의 예상 출력]
지연 횟수 {'DIE-A-01': 4, 'DIE-B-01': 2, 'DIE-B-02': 2, 'DIE-A-02': 1, 'DIE-C-01': 0}
점검 대상 ['DIE-A-01', 'DIE-B-01', 'DIE-B-02']
"""

# 문자열 하나가 작업 한 건입니다. 내용이 같아도 서로 다른 작업입니다.
records = [
    "DIE-A-01,20.7",
    "DIE-B-01,20.7",
    "DIE-B-01,20.8",
    "DIE-B-02,20.6",
    "DIE-A-01,20.6",
    "DIE-A-01,20.6",
    "DIE-A-01,20.9",
    "DIE-A-01,20.9",
    "DIE-B-02,20.9",
    "DIE-A-01,20.8",
    "DIE-B-01,21.0",
    "DIE-A-01,20.8",
    "DIE-A-02,20.8",
    "DIE-A-02,20.9",
    "DIE-B-02,20.8",
    "DIE-B-01,20.9",
    "DIE-A-01,20.9",
    "DIE-A-02,20.7",
    "DIE-A-01,20.9",
    "DIE-B-02,20.8",
    "DIE-B-02,20.9",
    "DIE-B-02,20.7",
    "DIE-B-02,20.8",
    "DIE-B-02,20.7",
    "DIE-C-01,20.7",
]
time_limit = 20.8
min_delays = 2

# ── 06_02 풀이 ────────────────────────────────────────────
# 주어진 변수를 사용하세요. 설비 ID나 기록 순서가 달라져도 동작해야 합니다.

# 리스트에 있는 문자열을 꺼내서 콤마 기준 dict로 분류

records_dict = {}

for rec in records:
    key, value = rec.split(",")
    if key not in records_dict:
        records_dict[key] = 0  # dict에 받는 새로운 값은 0. 구조 파악하기가 어려웠음
    if (
        float(value) > time_limit
    ):  # value가 time_limit 초과일 때마다 dict에 1씩 추가로 카운트
        records_dict[key] += 1

print(f"지연 횟수: {records_dict}")
# 지연횟수: {'DIE-A-01': 4, 'DIE-B-01': 2, 'DIE-B-02': 2, 'DIE-A-02': 1, 'DIE-C-01': 0}
# records_dict의 value 값 찾아서 >= 2 인것만 rec_test에 받아서 출력하기

rec_test = []

for key, value in records_dict.items():
    if int(value) >= 2:
        rec_test.append(key)


print("점검 대상: ", rec_test)
# 점검 대상:  ['DIE-A-01', 'DIE-B-01', 'DIE-B-02']
