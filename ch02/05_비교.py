"""
챕터 02 실습5 - 비교
"""

점수 = int(input("점수 입력: "))
출석 = int(input("출석 입력: "))

print(점수 >= 60) # T
print(점수 == 75) # T
print(점수 != 75) # F
print(60 <= 점수 < 90) # T

print()

print(점수 >= 60 and 출석 >= 20) # and 양쪽 모두 만족하면 True
print(점수 >= 60 or 출석 >= 20) # or 양쪽 중 하나만 만족하면 True
print(not (점수 >= 60)) # not 뒤에 결과를 반대로 반환

결과 = 점수 >= 60
print("결과: ", 결과, ", 자료형: ", type(결과).__name__)