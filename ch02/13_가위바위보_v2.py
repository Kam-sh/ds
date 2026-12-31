"""
챕터 02 실습13 - 가위바위보 v2: 입력 검사 (교재 12.2)
"""

import random

random.seed(3)                                  # 결과를 고정한다. 실제 게임에서는 이 줄을 삭제한다

손 = ["가위", "바위", "보"]
이김 = {"가위": "보", "바위": "가위", "보": "바위"}

# TODO 1. 입력받은 값의 앞뒤 공백을 제거한다 — .strip()
userChoice = input("가위, 바위, 보 중 하나를 입력하세요: ").strip()
# TODO 2. 입력값이 손 리스트에 없으면 형식 오류를 출력하고 판정하지 않는다 — not in
#         판정보다 먼저 검사한다
#         출력 예: 형식 오류 — 가위 · 바위 · 보가 아닌 입력: '주먹'
if userChoice not in 손:
    print(f"ValueError: 가위 · 바위 · 보가 아닌 입력 (입력 받은 값: {userChoice!r})")
# TODO 3. 리스트에 있으면 v1 의 판정을 실행한다
else:
    comChoice = random.choice(손)
    if userChoice == comChoice:
        결과 = "무승부"
    elif 이김[userChoice] == comChoice:
        # 사용자에게 입력 받은 값을 Key으로 이길 수 있는 경우의 수 value를 불러오고,
        # value는 랜덤 선택된 값과 같다면 유저가 승리
        결과 = "이김"
    else:
        결과 = "패배"
    print(f"결과: {결과} (사용자: {userChoice}, 컴퓨터: {comChoice})")