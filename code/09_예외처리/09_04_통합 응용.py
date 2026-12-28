# ? 실습 1. 검사 파일을 요약하는 함수 만들기 (작동못함)

# 상황09_03의 함수를 이용해 검사 파일 한 개의 요약을 딕셔너리로 반환하세요.
# 01파일 경로, 열 인덱스, 하한, 상한을 받는 analyze 함수를 작성하세요.
# 02기본 설정은 측정값 열(인덱스 2)과 0 이상 5000 이하입니다. 첫 줄은 제목입니다.
# 03지정한 칸이 없거나 수로 바꿀 수 없거나 범위를 벗어나면 그 행을 제외하세요.
# 04전체 건수와 유효 건수를 담고, 유효값이 있을 때만 평균을 소수 둘째 자리까지 넣으세요.
# 05파일이 없으면 ‘파일 없음’과 경로를 출력하고 None을 반환하세요.
# 호출과 반환값
# ("data/09_ict_inspection_dirty.csv")
# {'total': 21, 'valid': 16, 'mean': 1787.11}

# ! 9-3 실습에서 만든 함수 사용하는 거였음 try except 들어가야함.
import csv


def analyze(path, index=2, low=0, high=5000):
    rows = read_csv_file(path)

    valid, invalid = verify_rows(data=rows, idx=2)
    calc_stats(data=valid, idx=2)

    result = {"total": len()}


print(analyze("data/09_ict_inspection_dirty.csv"))
# 실습 2. 파일이 누락된 날의 분석 결과 확인하기

# 상황실습 1의 함수를 그대로 사용해 파일 하나가 빠져도 끝까지 분석하는지 확인하세요.
# 01실습 1의 마지막 호출을 바꿔 data 폴더에서 다음 세 파일을 차례로 분석하세요.
# 02 09_ict_inspection.csv → 09_없는파일.csv → 09_ict_inspection_dirty.csv
# 03파일별로 경로와 결과를 출력하세요. 없는 파일은 안내만 한 번 표시하세요.
# 04실습용 파일은 9000 이상 9999 이하로 범위를 바꿔 한 번 더 분석하세요.
# 05유효값이 하나도 없는 경우와 파일이 없는 경우의 반환값을 비교하세요.
# 확인할 결과원본은 15건에 평균 1897.68, 누락 안내 후 실습용은 16건에 평균 1787.11
# 추가 호출의 반환값은 {'total': 21, 'valid': 0}입니다

for file in files:
    result = analyze(file)
    if result == None:
        print("파일 없음")
    else:
        print(file, result)

print(analyze())
