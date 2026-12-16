# 실습 1. 조건에 맞는 값만 출력하기

temps = [25, 32, 28, 35, 19, 31, 27]

for temp in temps: 
    if temp > 30:
        print("고온:", temp)

# 실습 2. 두 조건을 모두 만족하는 값 고르기
op_hours = [3, 8, 12, 6, 10, 4, 9]

for hour in op_hours: 
    if 5 <= hour <= 10: 
        print(hour)

# ? 실습 3. 조건에 맞는 값만 골라 평균 구하기 # 어려웡
temps =  [3, 8, 12, 6, 10, 4, 9, 32, 36, 31]
high_sum = 0
count = 0

for temp in temps:
    if temp > 30:
        high_sum += temp
        count +=1
print (high_sum)
print (count)
print (f"고온 평균: {high_sum/count}")

# 실습 4. 조건에 맞는 값으로 새 리스트 만들기

temps = [25, 32, 28, 36, 19, 31, 31, 27]
high_temps = []

for i in temps:
    if i > 30: 
        high_temps.append(i)
print(high_temps, " / 개수", len(high_temps))

#실습 5. 값을 가공해 새 리스트 만들기

ctemp =  [25, 26, 24, 28, 27]
ftemp_list = []

for temp in ctemp:
    ftemp_list.append(temp * 1.8 + 32)

print(ftemp_list) 

#실습 6. 센서 데이터 종합 분석하기

temp_list = [25, 32, 28, 35, 27, 31, 24, 33, 29, 36]
total_sum = 0
high_temps = []

for temp in temp_list: 
    total_sum += temp 
    if temp > 30:
        high_temps.append(temp)

high_total_sum = 0
for temp in high_temps:
    high_total_sum += temp 

high_temps_list = len(high_temps)

print(f'''전체 평균: {total_sum / len(temp_list)} 
고온 개수: {high_temps_list} 
고온 평균: {high_total_sum/high_temps_list}''')


# ? 실습 6. 센서 데이터 종합 분석하기 다른풀이

temp_list = [25, 32, 28, 35, 27, 31, 24, 33, 29, 36]
total_sum = 0
total_total_sum = 0
len_high_temps = 0

for temp in temp_list: 
    total_sum += temp 
    if temp > 30:
        high_total_sum += temp
        len_high_temps += 1


print(f'''전체 평균: {total_sum / len(temp_list)} 
고온 개수: {high_temps_list} 
고온 평균: {high_total_sum/high_temps_list}''')






# temps = [25, 32, 28, 35, 27]
# for t in temps: # temps의 값을 반복마다 하나씩 t에 할당
#     if t > 30: # t가 30초과일 때만 특정 경고 문구 출력
#         print(t, "고온 주의")
# # 32 고온 주의 / 35 고온 주의
# #t가 30이하면 아무것도 하지 않음

# temps = [25, 32, 28, 35, 19]
# for t in temps: # temps의 값을 반복마다 하나씩 t에 할당
#     if t >= 30:
#         print(t, "고온") # t가 30 이상이면 고온 문구 출력
#     elif t < 20:
#         print(t, "저온")  # t가 20 미만이면 저온 문구 출력
# #t가 20 이상, 30 미만이면 아무것도 출력하지 않음

# temps = [25, 32, 28, 35, 27]
# biggest = temps[0] # 리스트의 첫 값으로 초기화

# for t in temps:  # temps의 값을 반복마다 하나씩 t에 할당
# # 반복마다 t를 해당시점의 biggest와 비교
# # t가 biggest보다 클때만 biggest를 t로 교체 
#     if t > biggest: 
#         biggest = t   # 더 크면 갱신
# print(biggest)        # 35

# temps = [25, 32, 28, 35, 27] #temps의 값을 반복마다 하나씩 t에 할당
# high = [] #  빈 리스트로 초기화 
# for t in temps:# 반복마다 t를 30과 비교해서 30보다 큰 것은 high리스트에 저장
#     if t > 30:  #t가 30초과일때만 동ㅈ가
#         high.append(t) #현재 반복수에 할당
# print(high)              # [32, 35]