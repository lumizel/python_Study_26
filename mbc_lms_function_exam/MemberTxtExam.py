# 회원관리용 더미데이터를 파일(메모장)로 저장하여 관리해보자.
import os

# 회원관리 curd를 사용자 지정 함수로 만들어 보자.
# c : 회원가입
# r : 회원리스트 관리자인경우 회원암호 변경, 블랙리스트로생성, 권한 부여
# r : 로그인 id와 pw를 활용하여 로그인 상태 유지 common
# u : 회원정보 수정
# d : 회원탈퇴, 회원비활성화

# 프로그램에서 사용될 변수들
# 전역변수(global) -> py 파일 안에서 전체적으로 사용되는 변수
# 지역변수(local) -> while, if, for, def안에서 사용되는 변수
run = True  # while 에서 전체적으로 사용되는 변수(프로그램 구동)
session = None  # 로그인상태 저장용 -> 로그인한 사용자의 리스트 인덱스 기억용
FILE_NAME = "members_txt.txt"  # 회원 정보를 저장할 메모장 파일명
members = []  # 지금은 비어있지만 좀 있다 메모장에 있는 내용을 가져와 리스트 처리함. 2차원 배열로 될 것이다.


# [[   ]],[[       ]],[[       ]]......
# members 구조 :
# [아이디, 비밀번호, 이름, 권한, 활성화여부]
# 0       1        2      3     4

# members[1][3] -> 두번째 회원의 권한

#  변수 - uid    pw       name     role    active
# 값 - 'kkw'  '1234'   '김기원'  'admin'  True
# kkw|1234|김기원|admin|True로 메모장에 저장될 예정

# 파일 처리용 함수들
def save_members():
    """
    members 리스트 내욜을 members.txt 파일에 저장

    """
    with open(FILE_NAME, "w", encoding='utf-8') as f:  # with은 자동으로 close를 진행함.
        #      상수      덮어쓰기   한글처리용        파일객체(파일이 들어있는 변수)
        #                a = 추가용
        # 메모리에 있는 리스트를 | 로 연결하여 한줄로 저장
        for member in members:  # members는 메모리에 있는 2차원 배열
            line = f'{member[0]}|{member[1]}|{member[2]}|{member[3]}|{member[4]}\n'
            #               kkw|       1234|     김기원|       admin|      True
            f.write(line)


# save_members 함수 종료

def load_members():  # 택스트 파일을 전체 불러와 리스트로 만든다. 왜?? 중간수정이 안됨....
    """
    members.txt 파일을 읽어서 members 리스트에 저장

    """
    # 파일이 없으면 새파일 생성 (암기)
    if not os.path.exists(FILE_NAME):  # 지금 디렉토리에 FILE_NAME이 없으면
        #  현재 경로 - os.path  -> os는 내부 라이브러리지만 기본적으로 포함되지 않아 import 해야 함.
        save_members()  # 빈 파일이 members.txt로 생성된다.
        return

    # 파일을 있으면 파일을 열어서 한 줄씩 읽기를 해야함.
    with open(FILE_NAME, "r", encoding='utf-8') as f:
        #      멤버.txt   일기전용    한글지원        f라는 변수에 넣음
        for line in f:  # f 파일내용을 한줄씩 line 변수에 넣음
            print(f'변조 전 데이터 : {line}')
            # kkw|1234|김기원|admin|True

            # 줄 끝에 엔터 제거, | 분류된거 리스트화 해야함
            data = line.strip().split('|')
            #          맨뒤에 엔터제거
            #                      |를 기준으로 나눈다.

            # 변조 후 데이터를 확인해보면 모두 다 문자열로 처리됌
            # 문자열 True를 블라인 타입으로 변환 - 블라인 타입이 true false 말하는 것임.
            data[4] = True if data[4] == 'True' else False
            # 받는 변수 넣을 값      date 4번째가 문자열 True이면
            #                                   아니면 False를 넣음
            # if data[4] == 'True':
            #    date[4] = True
            # else:
            #    date[4] = False

            print(f'변조 후 데이터 : {data}')
            print('-----------------------------------')

            # 마지막 members 리스트에 넣는다
            members.append(data)


# load_members 함수 종료


# 프로그램에서 사용될 함수들
def member_add():
    # 회원가입용 함수
    print("member_add 함수로 진입합니다.")
    # 회원가입에 필요한 기능을 넣음
    uid = input('아이디 : ')
    # 아이디 중복검사
    for member in members:
        if member[0] == uid:  # {member[0]}|{member[1]}|{member[2]}|{member[3]}|{member[4]}
            #                    uid          pw          name       role        active
            print('이미 존재하는 아이디입니다.')
            return  # 함수를 빠져나와 메인메뉴로 돌아감

    # else 처리없이 return으로 처리함

    pw = input('비밀번호 : ')
    name = input('이름 : ')

    # 권한 선택
    print('1. admin  2. manager  3. user ')
    roleSelect = input('권한 선택 : ')
    role = 'user'  # 잘못 클릭해도 user 권한으로 기본값 주기
    if roleSelect == '1':
        role = 'admin'
    elif roleSelect == '2':
        role = 'manager'
        # =========입력 종료=============
        print(f'아이디 : {uid} 이름 : {name}')
        print(f'권한 : {role}   암호 : {pw}')
        # =========입력 값 확인===========

    save_True = input('저장하려면 y를 누르세요. : ')
    if save_True == 'y':
        members.append([uid, pw, name, role, True])  # 리스트로 만듦
        save_members()  # 리스트를 파일에 저장
        print('회원가입완료')


# member_add()함수 종료

print("member_add 함수를 종료합니다.")


# 회원가입용 함수 종료

def member_login():
    # 가입된 회원을 확인하여 로그인 처리 후 common 변수에 인덱스를 넣음
    print("member_login 함수로 진입합니다.")
    # 로그인에 필요한 기능을 넣음
    global session  # 전역변수로 생성한 값을 가져옴. (이미 로그인한 상태? none이면 로그인x상태)
    #                                              인덱스
    uid = input('아이디 : ')
    pw = input('비번 : ')  # 키보드로 아이디와 비번을 입력하고 변수에 넣음

    # 회원 목록에서 아이디를 검색해서 찾음
    for idx, member in enumerate(members):
        # enumerate() for문은 반복문으로 인덱스(주문)를 찾아옴
        print('idx : ', idx)  # idx -> 1차원 주소
        print('member : ', member)  # member -> 2차원 리스트

        # idx: 0
        # member: ['kkw', '1234', '김기원', 'admin', True]
        # idx: 1
        # member: ['ljh', '4321', '임효정', 'manager', True]
        # idx: 2
        # member: ['ljj', '5678', '이재정', 'user', True]
        # idx: 3
        # member: ['ymy', '0807', '여민엽', 'user', True]

        if member[0] == uid:  # 키보드로 입력한 uid와 리스트에 있는 값이 같으면 아이디를 찾음

            if not member[4]:  # active 상태 확인 false면 (not이라)
                print('로그인 할 수 없는 계정입니다.(블랙리스트/비활)')
                return  # 로그인 중단 member_login 함수를 종료

            # 비밀번호 확인
            if member[1] == pw:  # 키보드로 입력한 암호화 리스트[1] 암호가 같으면
                session = idx  # 전역변수에 로그인한 주소를 넣음
                print(f'{member[2]}님 로그인 성공')
                print(f'{member[3]}권한으로 로그인되셨습니다.')

                if member[3] == 'admin':
                    member_admin()
                return  # 로그인 중단 member_login 함수를 종료


            else:
                print('비번이 다릅니다. 초기메뉴로 리턴합니다.')
                return
            # else: #예외 발생 가능성이 있음. for로 찾으면서 없으면 출력이 될 수 있음
            print('찾는 아이디가 없습니다.')

    print('존재하지 않는 아이디입니다.')  # for문이 진행하면서 return에 없는 경우

    print("member_login 함수를 종료합니다.")


# 회원로그인용 함수 종료

def member_admin():
    # 관리자가 로그인 했을 경우 할수 있는 기능을 작성
    print("member_admin 함수로 진입합니다.")
    global session

    if session == None:
        print('비로그인 상태입니다.')
        return

    if members[session][3] != 'admin':
        print('관리자만 이용 가능합니다.')
        return


    while True:
            admin_menu()
            select = input('>>> : ')
            if select == '1':
                print('회원 암호 변경 메뉴입니다.')
                admin_mo_id = input('회원 암호를 변경할 회원의 아이디를 입력해주세요. : ')
                found = False
                for idx, member in enumerate(members):

                    if member[0] == admin_mo_id:
                        print(f'[{member[2]}]님의 정보를 찾았습니다.')
                        found = True
                        new_pw = input('새 비밀번호 입력: ')

                        members[idx][1] = new_pw
                        save_members()  # 변경사항 파일 저장
                        print(f'{member[2]}님의 비밀번호가 변경되었습니다. 변경 된 비밀번호 : {member[1]}')

                if not found:
                    print('존재하지 않는 아이디입니다.')

            elif select == '2':
                print('블랙리스트 생성 메뉴입니다.')
                black_uid = input('블랙리스트에 등록할 아이디를 입력해주세요. : ')
                found = False
                for idx, member in enumerate(members):
                    if member[0] == black_uid:
                        found = True
                        print(f'{member[2]}님의 정보를 찾았습니다.')
                        if input(f'{member[2]}님을 블랙리스트에 등록하시겠습니까?(y) : ') == 'y':
                            member[4] = False
                            print('블랙리스트 등록이 완료되었습니다.')
                            save_members()
                        else:
                            print('블랙리스트 등록 취소')
                if not found:
                    print('존재하지 않는 아이디입니다.')

            elif select == '3':
                print('블랙리스트 해제 메뉴입니다.')
                black_unlock_uid = input('블랙리스트를 해제 할 아이디를 입력해주세요. : ')
                found = False
                for idx, member in enumerate(members):
                    if member[0] == black_unlock_uid:
                        found = True
                        print(f'{member[2]}님의 정보를 찾았습니다.')
                        if input(f'{member[2]}님을 블랙리스트 등록 해지를 하시겠습니까?(y) : ') == 'y':
                            member[4] = True
                            print('블랙리스트 해지가 완료되었습니다.')
                            save_members()
                        else:
                            print('블랙리스트 해지 취소')
                if not found:
                    print('존재하지 않는 아이디입니다.')

            elif select == '4':
                print('회원 권한 메뉴입니다.')
                role_uid = input('회원 권한을 부여할 아이디를 입력해주세요. : ')

                if role_uid == members[session][0] : #or member[3] == 'admin':
                    print('관리자의 권한은 수정할 수 업습니다.')
                    return

                found = False
                for idx, member in enumerate(members):
                    if member[0] == role_uid:
                        found = True
                        if member[3] == 'admin':
                            print("관리자 계정은 수정해줄 수 없습니다.")
                            break

                        print(f'{member[2]}님의 정보를 찾았습니다.')
                        new_role = input(f'{member[2]}님께 회원 권한을 부여하시겠습니까?(y) : ')
                        if new_role == 'y':
                            member_add_menu()
                            choice = input('>>> : ')
                            if choice == '1':
                                member[3] = 'admin'
                            elif choice == '2':
                                member[3] = 'manager'
                            elif choice == '3':
                                member[3] = 'user'
                            else:
                                print('잘못된 입력입니다.')
                            print(f'{member[2]}님의 회원 권한을 {member[3]}로 수정하였습니다.')
                            save_members()
                        else:
                            print('권한 부여 취소')
                if not found:
                    print('존재하지 않는 아이디입니다.')

            elif select == '5':
                print('회원 전체 보기 메뉴입니다.')
                print(f'이름\t 아이디\t 비번\t 권한\t 활성화')
                for member in members:
                    print(f'{member[2]}\t{member[0]}\t{member[1]}\t{member[3]}\t{member[4]}')

            elif select == '6':
                return

            else:
                print('관리자만 이용가능합니다.')

    print("member_admin 함수로 종료합니다.")


# 관리자가 사용자 변경사항 함수 종료

def member_logout():
    # 회원 로그아웃으로 상태 변경 -> common 값을 None으로 변경
    print("member_logout 함수로 진입합니다.")
    # 로그인 상태인지를 확인하고 session을 None으로 변경
    global session

    if session == None:
        print('비로그인 상태입니다.')
        return

    print(f'{members[session][2]}님께서 로그인 중입니다.')
    out_id = input('로그아웃 하시겠습니까? (y) : ')
    if out_id == 'y':
        session = None
        print('로그아웃이 완료되었습니다.')
    else:
        print('로그아웃을 취소합니다.')

    print("member_logout 함수를 종료합니다.")


# 로그아웃 함수를 종료

def member_modify():
    # 회원 정보 수정
    print("member_modify 함수로 진입합니다.")
    # 로그인 상태인지를 확인하고 자산의 정보를 확인하고 수정한다.

    global session

    if session == None:
        print('비로그인 상태입니다.')
        return

    print(f'{members[session][2]}님께서 로그인 중입니다.')
    print('회원 정보 수정 메뉴입니다.')
    mo_uid = input('새 아이디 : ')
    mo_pw = input('새 비번 : ')
    if input('회원정보 수정을 완료하시겠습니까?(y) : ') == 'y':
        members[session][0] = mo_uid
        members[session][1] = mo_pw
        print('수정 완료')
        print(f'아이디 : {members[session][0]}')
        print(f'비번 : {members[session][1]}')
    else:
        print('회원 정보 수정을 취소합니다.')

    save_members()

    print("member_modify 함수를 종료합니다.")


# 회원정보 수정 종료

def member_delete():
    # 회원 탈퇴 또는 회원 유휴등 처리
    print("member_delete 함수로 진입합니다.")
    # 로그인 상태인지를 확인하고 탈퇴는 pop, 유휴(active=False)
    global session

    if session == None:
        print('비로그인 상태입니다.')
        return

    print(f'{members[session][2]}님께서 로그인 중입니다.')
    del_uid = input('회원 탈퇴를 하시려면 1번을, 비활성화는 2번을 눌러주세요. : ')
    if del_uid == '1':
        if input('회원 탈퇴를 진행하시겠습니까?(y) : ') == 'y':
            members.pop(session)
            session = None
            print('회원 탈퇴가 완료되었습니다.')

        else:
            print('회원 탈퇴 취소합니다.')

    elif del_uid == '2':
        if input('회원 비활성화를 진행하시겠습니까?(y) : ') == 'y':
            members[session][4] = False
            session = None
            print('비활성화 되었습니다.')

    save_members()

    print("member_delete 함수를 종료합니다.")


# 회원탈퇴 종료

# --------------------- 기능에 대한 함수 생성 끝----------------

def main_menu():
    print(f"""
    ==== 엠비씨아카데미 회원관리 프로그램입니다======
    1. 회원가입    2. 로그인     3. 로그아웃
    4. 회원정보수정      5. 회원탈퇴
    6. 관리자 메뉴     9. 프로그램 종료
    """)


# 메인메뉴용 함수 종료

def member_add_menu():  # 회원가입에서 사용할 메뉴
    print(f"""
    ----- 회원권한을 확인하세요.---------
    1. 관리자    2. 팀장    3. 일반사용자 
    """)


def admin_menu():
    print(f'''
-----------------관리자 메뉴입니다.------------------
1. 회원암호 변경   2. 블랙리스트 생성 3. 블랙리스트 해제   
4. 회원 권한 부여  5. 회원 전체 보기  6. 돌아가기
''')


# ------------------ 메뉴 함수 끝 ------------------

# 프로그램 시작!!!!

load_members()  # 프로그램 시작 시 파일을 불러오기 -> 1번만 2차원 배열로 불러오기
print(members)

while run:  # 메인 프로그램 실행 코드
    main_menu()  # 위에서 만든 메인 메뉴함수를 실행

    if session == None:
        print('현재 비로그인 상태입니다. 로그인 하려면 2번을 누르세요.')
        print('회원이 아니면 1번을 누르세요.')
    else:
        print(f'{members[session][2]}님 환영합니다.')

    select = input(">>>")  # 키보드로 메뉴 선택
    if select == "1":  # 회원가입 코드
        member_add()  # 회원가입용 함수 호출

    elif select == "2":  # 로그인 메뉴 선택
        member_login()  # 로그인용 함수 호출

    elif select == "3":  # 로그아웃 메뉴 선택
        member_logout()  # 로그아웃 함수 호출

    elif select == "4":  # 회원정보 수정 선택
        member_modify()  # 회원정보 수정 함수 호출

    elif select == "5":  # 회원탈퇴 선택
        member_delete()  # 회원정보 삭제 함수 호출

    elif select == "6":
        member_admin()

    elif select == "9":  # 프로그램 종료 선택
        run = False

    else:
        print("잘못 입력하셨습니다.")
# while문 종료