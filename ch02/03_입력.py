"""
챕터 02 실습3 - input의 변환값
"""

age = input("age: ") # 입력한 내용은 항상 문자열(str)
print("age:", age)

print("iptValue: ", repr(age)) # repr(): 따음표까지 출력
print("value type:", type(age).__name__)
print("length: ", len(age))
print()
print("문자열로 더한 결과: ", age + 1)
print("정수로 더한 결과: ", int(age)+1)