#import time

"""
챕터 01 - 프로필 카드 v2
"""

이름 = "철수"
태어난해 = 1999
사는곳 = "서울"

올해 = 2027
#int(time.strftime("%Y")) -> Windows의 시간 정보에서 연도를 가져옴
#(str으로 가져와 나이 계산의 오류가 생김으로 int형으로 자료형 변환)
#print(type(time.strftime("%Y")))
나이 = 올해 - 태어난해

print("=" * 34)
print(f"이름: {이름}") # f-string - {} 위치에 변수의 값이 들어간다.
print(f"나이: {나이}")
print(f"사는 곳: {사는곳}")
print("=" * 34)