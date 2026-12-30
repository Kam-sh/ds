"""
챕터 02 실습7 — 조건문(if, elif, else)
"""

score = int(input("점수 입력: "))

if(score >= 90):
    등급 = "A"
elif(score >= 80):
    등급 = "B"
elif(score >= 70):
    등급 = "C"
else:
    등급 = "F"

print(f"{score}점: {등급}")

if score >= 90:
    print("우수상")
print("판정 끝")