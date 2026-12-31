"""
챕터 02 실습9 — 가위바위보 v1: 판정 (교재 12.1)
"""
import random

random.seed(3)                                  # 결과를 고정한다(챕터 01). 실제 게임에서는 이 줄을 삭제한다

Choice = ["가위", "바위", "보"]
win = {"가위":"보", "바위":"가위", "보":"바위"} # 이기는 수를 미리 정리

# TODO 1. 사용자의 손을 input() 으로 입력받는다
uChoice = input("가위, 바위, 보 중 하나를 입력하세요: ")
# TODO 2. 컴퓨터의 손을 random.choice(손) 으로 고른다
cChoice = random.choice(Choice)
# TODO 3. 무승부 → 승리 → 패배 순서로 판정해 출력한다
#         출력 예: 사용자 바위 · 컴퓨터 가위 → 승리
print("="*30)
print("결과: ", end='')
if uChoice == cChoice: # 빠른 재시도를 위한 무승부 우선 판단
    print("무승부")
# 사용자에게 입력 받은 값을 Key으로 이길 수 있는 경우의 수 value를 불러오고,
# value는 랜덤 선택된 값과 같다면 유저가 승리
elif win[uChoice] == cChoice: 
    print("승리")
else:
    print("패배")

print(f"(사용자: {uChoice}, 컴퓨터: {cChoice})")
print("="*30)