ageClf = [[6, "영유아"],
          [12, "어린이"], 
          [18, "청소년"], 
          [64, "일반"], 
          [120, "경로"]]

pirceClf = {"영유아":0,
            "어린이":7000,
            "청소년":9000,
            "일반":12000,
            "경로":6000}

earlyBirdDiscount = 0
birthdayDiscountValue = 1000
birthdayFirstDiscount = True

# 입력 받기
while(True):
    # 나이의 입력이 비었거나, 0세 미만, 120 초과의 나이의 경우 재입력
    age = input("나이를 입력하세요: ").strip()
    if age == "" or int(age) < 0 or int(age) > 120:
        print("잘못된 입력입니다.")
        continue
    age = int(age)
    # 상영 시간 입력이 비었거나, 24 이상의 숫자일 때 재입력 
    cTime = input("상영 시간을 입력해주세요(0~23): ").strip()
    if cTime == "" or int(cTime) > 23:
        print("잘못된 입력입니다.")
        continue
    cTime = int(cTime)
    birthday = input("생일 쿠폰을 적용하시겠습니까? (y, n): ").strip()
    if birthday == 'y':
        birthdayDiscount = True
    elif birthday == 'n':
        birthdayDiscount = False
    else:
        print("잘못된 입력입니다. (y 또는 n으로 입력하세요.)")
        continue
    break

# 고객 구분
# 영유아
if age >= 0 and age <= ageClf[0][0]:
    cAgeInfo = ageClf[0][1]
# 어린이
elif age <= ageClf[1][0]: 
    cAgeInfo = ageClf[1][1]
# 청소년
elif age <= ageClf[2][0]: 
    cAgeInfo = ageClf[2][1]
# 일반
elif age <= ageClf[3][0]: 
    cAgeInfo = ageClf[3][1]
# 경로
elif age <= ageClf[4][0]: 
    cAgeInfo = ageClf[4][1]
# age < 0 or age > 120
else: 
    print("ageLimitError")

# 기본 요금
defaultCost = pirceClf[cAgeInfo]

#할인 시스템
# 조조 할인만
if cTime >= 0 and cTime < 10:
    earlyBirdDiscount = int(pirceClf[cAgeInfo]/10*2)
    finalCost = defaultCost - earlyBirdDiscount
# 생일 할인만
elif birthdayDiscount:
    finalCost = defaultCost - birthdayDiscountValue
# 생일 할인 후 조조 할인
elif (birthdayFirstDiscount and birthdayDiscount) and (cTime >= 0 and cTime < 10):
    discount = (defaultCost - birthdayDiscountValue)
    earlyBirdDiscount= int(discount/10*2)
    finalCost = discount - earlyBirdDiscount
# 조조 할인 후 생일 할인
elif (not birthdayFirstDiscount and birthdayDiscount) and (cTime >= 0 and cTime < 10):
    earlyBirdDiscount = int(pirceClf[cAgeInfo]/10*2)
    finalCost = (defaultCost - earlyBirdDiscount) - birthdayDiscountValue
# 기본 최종 금액
else:
    finalCost = defaultCost

# 입장권 출력
print("="*31)
print(" "*6, "한빛시네마 입장권")
print("-"*31)
print(f"관람객    : {cAgeInfo} ({age}세)")
print(f"상영 시간 : {cTime:02d}시")
print(f"기본 요금 : {defaultCost:,}원")
if birthdayDiscount and earlyBirdDiscount == 0:
    print(f"생일 할인 : -{birthdayDiscountValue:,}원")
elif earlyBirdDiscount != 0 and not birthdayDiscount:
    print(f"조조 할인 : -{earlyBirdDiscount:,}원")
elif birthdayFirstDiscount:
    print(f"생일 할인 : -{birthdayDiscountValue:,}원")
    print(f"조조 할인 : -{earlyBirdDiscount:,}원")
elif not birthdayDiscountValue:
    print(f"조조 할인 : -{earlyBirdDiscount:,}원")
    print(f"생일 할인 : -{birthdayDiscountValue:,}원")
print("-"*31)
print(f"결제 금액 : {finalCost:,}원")
print("="*31)