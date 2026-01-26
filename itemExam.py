# 상품에 대한 crud를 구현
# c - 새 상품 등록
# r - 전체 상품 목록
#     단일 상품 자세히 보기
# u - 상품 수정
# d - 상품 품절(sold - out)


# 사용할 변수 - 전역변수 (globar)
run = True

item_names = ['노트북', '모니터']  # 상품명
unit_prices = [1200000, 400000]  # 단가
quantities = [40, 25]  # 수량
product_infor = ['AI용 삼성노트북', 'LG24인치 LED']  # 상품 정보
category = ['가전', '잡화']  # 상품 분류


# 사용할 함수(메서드)
def new_item():
    #print('new_item() 함수 호출 완료')
    print('새 상품 추가용 함수로 진입합니다.')
    # 새 상품 추가용 실행문....

    choice = input('상품 추가 할 카테고리를 선택해주세요. : ')

    if choice == '1':
        name = input('새 상품명 : ')
        price = int(input('가격 : '))
        quantity = int(input('수량 : '))
        infor = input('정보 : ')
        catego = input('분류 : ')

        if input("상품 추가를 완료하시겠습니까?(y/n) : ") == "y":
            item_names.append(name)
            unit_prices.append(price)
            quantities.append(quantity)
            product_infor.append(infor)
            category.append(catego)
            print('상품 추가를 완료했습니다.')

        else:
            print('상품 추가를 취소합니다.')

    elif choice == '2':
        name = input('새 상품명 : ')
        price = int(input('가격 : '))
        quantity = int(input('수량 : '))
        infor = input('정보 : ')
        catego = input('분류 : ')

        if input("상품 추가를 완료하시겠습니까?(y/n) : ") == "y":
            item_names.append(name)
            unit_prices.append(price)
            quantities.append(quantity)
            product_infor.append(infor)
            category.append(catego)
            print('상품 추가를 완료했습니다.')

        else:
            print('상품 추가를 취소합니다.')
    elif choice == '3':
        name = input('새 상품명 : ')
        price = int(input('가격 : '))
        quantity = int(input('수량 : '))
        infor = input('정보 : ')
        catego = input('분류 : ')

        if input("상품 추가를 완료하시겠습니까?(y/n) : ") == "y":
            item_names.append(name)
            unit_prices.append(price)
            quantities.append(quantity)
            product_infor.append(infor)
            category.append(catego)
            print('상품 추가를 완료했습니다.')

        else:
            print('상품 추가를 취소합니다.')
    elif choice == '4':
        name = input('새 상품명 : ')
        price = int(input('가격 : '))
        quantity = int(input('수량 : '))
        infor = input('정보 : ')
        catego = input('분류 : ')

        if input("상품 추가를 완료하시겠습니까?(y/n) : ") == "y":
            item_names.append(name)
            unit_prices.append(price)
            quantities.append(quantity)
            product_infor.append(infor)
            category.append(catego)
            print('상품 추가를 완료했습니다.')

        else:
            print('상품 추가를 취소합니다.')
    elif choice == '5':
        name = input('새 상품명 : ')
        price = int(input('가격 : '))
        quantity = int(input('수량 : '))
        infor = input('정보 : ')
        catego = input('분류 : ')

        if input("상품 추가를 완료하시겠습니까?(y/n) : ") == "y":
            item_names.append(name)
            unit_prices.append(price)
            quantities.append(quantity)
            product_infor.append(infor)
            category.append(catego)
            print('상품 추가를 완료했습니다.')

        else:
            print('상품 추가를 취소합니다.')
    else:
        print('잘못된 선택입니다.')

def item_list():
    # print('item_list() 함수 호출 완료')
    print('현재 판매중인 상품 리스트 입니다.')
    print(f'상품번호\t상품명\t가격\t수량')
    # 리스트 출력용 for item in item_names:
    for i in range(len(item_names)):
        print(f'{[i + 1]} | {item_names[i]} | {unit_prices[i]} | {quantities[i]}')


def item_view():
    # print('item_view() 함수 호출 완료')
    print('상품 자세히 보기')
    # 상품에 대한 상세 정보 표시
    item_list()
    print('------------------------------------------------------------------------------')
    detail_view = int(input("자세히 볼 상품의 번호를 입력해주세요. : ")) - 1

    print(f'상품명 \t가격 \t수량 \t정보 \t카테고리')
    print(f'{item_names[detail_view]} | {unit_prices[detail_view]} | {quantities[detail_view]} | {product_infor[detail_view]} | {category[detail_view]}')


def item_update():
    # print('item_update() 함수 호출 완료')
    print('상품 수정하기')
    # 상품 수정에 대한 상세 정보 표시
    item_list()
    print('------------------------------------------------------------------------------')
    update_item = int(input('수정할 상품의 번호를 입력해주세요. : ')) - 1
    print(f'상품명 \t가격 \t수량 \t정보 \t카테고리')
    print(
        f'{item_names[update_item]} | {unit_prices[update_item]} | {quantities[update_item]} | {product_infor[update_item]} | {category[update_item]}')
    print('상품 수정을 시작하겠습니다.')

    newname = input('새 상품명 : ')
    newprice = int(input('새 가격 : '))
    newquantity = int(input('새 수량 : '))
    newinfor = input('새 정보 : ')
    newcategory = input('새 분류 : ')

    if input("상품 수정을 완료하시겠습니까?(y/n) : ") == "y":
        item_names[update_item] = newname
        unit_prices[update_item] = newprice
        quantities[update_item] = newquantity
        product_infor[update_item] = newinfor
        category[update_item] = newcategory
        print('상품 수정을 완료했습니다.')

    else:
        print('상품 수정을 취소합니다.')


def item_delete():
    # print('item_delete() 함수 호출 완료')
    print('상품 품절 하기')
    # 상품 품절, 삭제하기
    item_list()
    print('------------------------------------------------------------------------------')
    del_item = int(input('품절 처리 할 상품의 번호를 입력해주세요. : ')) - 1
    print(f'상품명 \t가격 \t수량 \t정보 \t카테고리')
    print(f'{item_names[del_item]} | {unit_prices[del_item]} | {quantities[del_item]} | {product_infor[del_item]} | {category[del_item]}')
    print('------------------------------------------------------------------------------')

    if quantities[del_item] == 0:
        print(f'이미 {item_names[del_item]}이(가) 품절 되었습니다.')

    elif input("해당 상품을 품절 하시겠습니까?(y/n) : ") == "y":

        quantities[del_item] = 0

        print('상품 품절 처리를 완료했습니다.')

    else:
        print('상품 품절 처리를 취소합니다.')


def main_menu():
    print("""
=================================
엠비씨 아카데미 쇼핑몰 입니다.

1. 상품 등록
2. 상품 리스트
3. 상품 자세히 보기
4. 상품 수정
5. 상품 품절
9. 프로그램 종료

    """)


def item_add_menu():
    print("""
===== 상품 추가용 메뉴에 진입 =====
1. 교재
2. 잡화
3. 음식
4. 패션
5. 가전

9. 종료    
    """)


# 프로그램 주실행 코드 시작!
while run:
    main_menu()  # 메인메뉴 함수 호출하여 출력까지(이미 메인함수 안에 프린트가 있어서)
    select = input('숫자입력 : ')
    if select == '1':
        item_add_menu()  # 상품 추가용 메뉴 함수
        new_item()  # 상품 추가용 코드

    elif select == '2':
        item_list()

    elif select == '3':
        item_view()

    elif select == '4':
        item_update()

    elif select == '5':
        item_delete()

    elif select == '9':
        run = False

    else:
        print('잘못된 숫자를 입력하셨습니다.')
        print('다시 입력하세요.')








