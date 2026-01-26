# 커피 자판기를 만들어 보기... 과연... 내가 만들 수 있을까......gg
# 판매자로 커피 메뉴 등록, 수정, 품절 구현


run = True
log = None  # 판매자의 인덱스를 기억

#변수 리스트
products = [] #자판기 판매 상품
prices = [] # 메뉴 가격
pays = ['coin', 'paper', 'card'] # 지불 수단(화폐) - 동전, 지폐, 카드 coin, paper, card
stocks = []
ids = ['yyy']
pws = ['1234']
grades = ['admin']



menu = '''
=======================================
             커피 자판기
=======================================             
1. 커피 등록(판매자)
2. 커피 뽑기
3. 상품 수정(판매자)
4. 상품 삭제(판매자)
9. 커피 자판기 종료

'''

productMenu="""
---------------------------------------
커피 등록 메뉴입니다.

1. 판매자 확인
2. 커피 등록
3. 자판기 전체 메뉴 보기
9. 상위 메뉴 돌아가기

"""



updateMenu="""
----------------------------------------
상품 수정 메뉴입니다.

1. 상품 수정
9. 상위 메뉴 돌아가기

"""

doneMenu="""
----------------------------------------
상품 삭제 메뉴입니다.

1. 상품 삭제
9. 상위 메뉴 돌아가기

"""

while run:
    print(menu)
    select = input('1~4 숫자를 입력해주세요.')

    if select == "1":
        print('커피 등록 메뉴입니다.')
        subRun = True

        while subRun:
            print(productMenu)
            subSelect = input('>>>')
            if subSelect == "1":
                print('판매자 로그인을 해주세요..')

                id = input('아이디 : ') # 사전에 입력한 판매자 아이디
                pw = input('비밀번호 : ') # 사전에 입력한 판매자 비번

                if id in ids:
                    idx = ids.index(id)
                    if pw in pws[idx]:
                        print('판매자 확인이 완료되었습니다.')
                        log = idx
                    else:
                        print('잘못된 비밀번호 입니다.')
                else:
                    print('잘못된 아이디 입니다.')

            elif subSelect == "2":
                if log is None:
                    print('우선, 판매자 확인부터 해주십쇼.')
                    continue

                print('커피 등록 메뉴입니다.')
                product = input('상품명 : ')
                price = int(input('상품 가격 : '))
                stock = int(input('상품 재고 : '))

                if input("메뉴를 등록하시려면 'y'를 눌러주세요. : ") == 'y':
                    products.append(product)
                    prices.append(price)
                    stocks.append(stock)

                    print('등록 완료')
                else:
                    print('등록 취소')

            elif subSelect == "3":
                if log is None:
                    print('우선, 판매자 확인부터 해주십쇼.')
                    continue
                print('자판기 전체 메뉴보기입니다.')
                print('---------------------------------------')
                print(f'\t메뉴 \t가격 \t재고')

                if len(products) == 0 :
                    print('등록된 메뉴가 없습니다.')
                    continue

                for i in range(len(products)):
                    print(f'메뉴 : {products[i]} | 가격 : {prices[i]} | 재고 : {stocks[i]}')


            elif subSelect == "9":
                print('상위 메뉴로 돌아갑니다.')
                subRun = False

            else:
                print('잘못된 메뉴입니다.')


    elif select == "2": # 커피 구매 - 메뉴 번호 선택, 지불 수단, 잔돈, 품절 시 안내
        print('커피 뽑기 메뉴입니다.')
        subRun = True

        while subRun:
            print('---------------------------커피 뽑기----------------------------')
            if len(products) == 0:
                print('등록된 메뉴가 없습니다.')
                continue

            for i in range(len(products)):
                print(f'No.{i+1} | 메뉴 : {products[i]} ㅣ 가격 : {prices[i]}원 | 재고 : {stocks[i]}')
            print('---------------------------------------------------------------')
            choice = input('구매하실 음료의 번호를 눌러주세요. : ')

            if choice.isdigit():
                idx = int(choice) - 1

                if stocks[idx] <= 0:
                    print(f'{products[idx]}가 품절되었습니다.')
                    continue

                buyProduct = products[idx]
                buyPrice = prices[idx]
                buyStock = stocks[idx]
                print('선택하신 메뉴를 확인합니다.')
                print(f'메뉴명 : {buyProduct}, 가격: {buyPrice}, 재고 : {buyStock}')
                print('--------------------------결제 수단-----------------------------')
                print('1. 동전 |2. 지폐 |3. 카드')
                pay = input('결제 수단을 선택해주세요. : ')

                if pay == '1' or pay == '2': #1은 동전 지폐(현금) 계산
                    coinPay = int(input('현금을 넣어주세요. : ')) # 넣은 동전
                    if coinPay >= buyPrice :
                        stocks[idx] -= 1
                        change = coinPay - buyPrice
                        print('결제가 완료되었습니다.')
                        print('잠시 후 주문하신 메뉴와 잔돈이 나오겠습니다.')
                        print(f'메뉴명 : {buyProduct}, 재고 : {stocks[idx]}, 잔돈 : {change}원')

                        if change > 0 :
                            print(f'잔돈은 {change}원 입니다.')
                            subRun = False

                        else:
                            print("잔돈은 0원입니다.")
                            subRun = False

                    else:
                        print('금액이 부족합니다.')

                elif pay == '3':
                    print('카드를 넣어주세요.')
                    buyPrice = prices[idx]
                    cardPay = input('카드를 결제를 진행하시겠습니까? (y/n) : ')
                    if cardPay == 'y' :
                        stocks[idx] -= 1
                        print(f'{buyPrice}원 결제가 완료되었습니다.')
                        print('잠시 후 주문하신 메뉴가 나오겠습니다.')
                        print(f'메뉴명 : {buyProduct}, 재고 : {stocks[idx]}')
                        subRun = False

                    else:
                        print('카드 결제를 취소합니다.')

            else:
                print('등록되지 않은 메뉴입니다.')

    elif select == "3": # 상품 수정
        print('상품 수정 메뉴입니다.')
        subRun = True

        if log is None: # 판매자 확인
            print('우선, 판매자 확인부터 해주십쇼.')
            continue

        while subRun:
            print(updateMenu)
            subSelect = input('>>>')

            if subSelect == "1":
                product = input('수정할 상품명을 입력해주세요. : ')

                if product in products:
                    idx = products.index(product)
                    print('상품을 불러옵니다.')
                    print(f'상품명 : {products[idx]}, 가격 : {prices[idx]}, 재고 : {stocks[idx]}')

                    newproduct = input('새 상품명 : ') # 수정할 상품명
                    newprice = int(input('새 가격 : ')) # 수정할 가격
                    newstock = int(input('새 재고 : ')) # 수정할 재고

                    products[idx] = newproduct  # 새 이름으로 교체
                    prices[idx] = newprice # 새 가격으로 교체
                    stocks[idx] = newstock # 새 재고로 교체

                    print('상품 수정 완료')
                    print(f'상품명 : {products[idx]}, 가격 : {prices[idx]}, 재고 : {stocks[idx]}')
                else:
                    print('상품 수정 취소')
            elif subSelect == "9":
                print('상위 메뉴로 돌아갑니다.')
                subRun = False
            else:
                print('잘못된 메뉴입니다.')


    elif select == "4":
        print('상품 삭제 메뉴입니다.')
        subRun = True

        if log is None: # 판매자 확인
            print('우선, 판매자 확인부터 해주십쇼.')
            continue

        if len(products) == 0:
            print('등록된 메뉴가 없습니다.')
            continue

        while subRun:
            print(doneMenu)
            subSelect = input('>>>')

            if subSelect == "1":
                product = input('삭제 처리 할 상품명을 입력해주세요. : ')

                if product in products:
                    idx = products.index(product)
                    print('상품을 불러옵니다.')
                    print(f'상품명 : {products[idx]}, 가격 : {prices[idx]}, 재고 : {stocks[idx]}')

                    if input("상품을 삭제 하시려면 'y'를 눌러주세요. : ") == 'y':
                        products.pop(idx)
                        prices.pop(idx)
                        stocks.pop(idx)
                        print('삭제 완료')
                    else:
                        print('삭제 취소')

                else:
                    print('존재하지 않는 상품입니다.')

            elif subSelect == "9":
                print('상위 메뉴로 돌아갑니다.')
                subRun = False
            else:
                print('잘못된 메뉴입니다.')

    elif select == "9":
        print('커피 자판기를 종료합니다.')
        run = False

    else:
        print('잘못된 메뉴입니다.')






