changeList = [50000, 10000,
              5000, 1000,
              500, 100,
              50, 10]
changeCntList = [0,0,
                 0,0,
                 0,0,
                 0,0]

price = int(input("결제 금액: "))
pay = int(input("받은 금액: "))

if pay < price:
    change = price - pay
    print(f"\n받은 금액이 {change}원 부족합니다.")
else:
    cnt = 0
    change = pay - price
    for ch in changeList:
        changeCntList[cnt] = change // ch
        change = change % ch
        cnt += 1

    # 거스름 돈 출력
    print("\n거스름 돈")
    for i in range(len(changeList)):
        if changeList[i] > 500:
            if changeList[i] > 5000:
                print(f"{changeList[i]}원 : {changeCntList[i]}장")
            else:
                print(f"{changeList[i]}원 \t: {changeCntList[i]}장")
        else:
            print(f"{changeList[i]}원 \t: {changeCntList[i]}개")