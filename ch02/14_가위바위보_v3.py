"""
챕터 02 — 가위바위보 v3: 3판 2선승 (교재 12.3)
while · continue 는 챕터 03 에서 다룬다.
"""
import random

random.seed(3)                                  # 결과를 고정한다. 실제 게임에서는 이 줄을 삭제한다

손 = ["가위", "바위", "보"]
이김 = {"가위": "보", "바위": "가위", "보": "바위"}

내점수 = 0
컴점수 = 0
판 = 0

while 내점수 < 2 and 컴점수 < 2:
    userChoice = input("가위, 바위, 보 중 하나를 입력하세요: ").strip()
    # 입력 오류 체크
    if userChoice not in 손:
        print(f"입력 형식이 잘못 되었습니다. (입력 받은 값: {userChoice!r})")
        continue
    # 승패 판단
    else:
        comChoice = random.choice(손)
        if userChoice == comChoice:
            result = "무승부"
        elif 이김[userChoice] == comChoice:
            내점수+=1
            result = "승리"
            판+=1
        else:
            컴점수+=1
            result = "패배"
            판+=1
    # 매 승부마다 출력
    print(f"{판}판: 사용자 {userChoice} · 컴퓨터 {comChoice} -> {result} (점수 {내점수}:{컴점수})")
    print()
# 최종 결과 출력
if 내점수 > 컴점수:
    print(f"최종 결과: 사용자 승리 ({내점수}:{컴점수})")
else:
    print(f"최종 결과: 사용자 패배 ({내점수}:{컴점수})")