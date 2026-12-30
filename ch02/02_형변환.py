"""
챕터 02 실습2 - 형 변환
"""

print("[변환]")
print('int("20") + 1 = ', int("20") + 1)
print('float("3.5") * 2 =', float("3.5") * 2)     # 문자열 → 실수
print('str(20) + "살"   =', str(20) + "살")       # 정수 → 문자열

print()
print("[버림과 반올림]")
print("int(3.9) = ", int(3.9)) # int()는 소수 부분을 버린다.
print("int(3.1) = ", int(3.1))
print("int(-3.9) = ", int(-3.9))
print("round(3.9) = ", round(3.9)) # round는 반올림 결과가 짝수면 반올림.
print("round(3.5) = ", round(3.5))
print("round(4.5) = ", round(5.5))
