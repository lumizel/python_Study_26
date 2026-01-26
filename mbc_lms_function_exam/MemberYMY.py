# 회원관리 crud를 사용자 지정 함수로 만들어보자.
# c - 회원가입
# r - 회원리스트 관리자인 경우 회원암호 변경, 블랙리스트 생성, 권한 부여
#     로그인 id와 pw를 활용하여 로그인 상태 유지 session변수를 활용
# u - 회원정보 수정
# d - 회원탈퇴, 회원비활성화


#프로그램에서 사용할 변수
run = True
session = None

#프로그램에서 사용할 리스트 들
ids = ['kkw', 'lhj', 'ljj']
pws = ['1234', '5678', '8888']
names = ['김기원', '임효정', '이재정']
roles = ['admin', 'manager', 'user']
active = [True, True, True]

def member_add():
    #회원가입 함수
    #print('member add 함수로 진입')
    new_id = input('아이디 : ')
    if new_id in ids:
        print('이미 존재하는 아이디입니다.')
        return
    else:
        new_pw = input('비밀번호 : ')
        new_name = input('이름 : ')
        member_add_menu()

        role_set = input('권한 선택 : ')
        if role_set == "1":
            new_role = 'admin'

        elif role_set == "2":
            new_role = 'manager'

        else:
            new_role = 'user'

        print(f'''
입력한 정보를 확인합니다.
이름 : {new_name} | 아이디 : {new_id}
비밀번호 : {new_pw} | 권한 : {new_role}''')

        save_select = input('저장하려면 y를 눌러주세요. : ')
        if save_select == 'y':
            print('저장을 시작합니다.')
            names.append(new_name)
            ids.append(new_id)
            pws.append(new_pw)
            roles.append(new_role)
            active.append(True)
            print('저장완료')

        else:
            print('회원 가입이 되지 않았습니다.')

def member_login() :
    #print('로그인 함수로 진입')

    global session

    if session is not None:
        print('이미 로그인한 상태입니다.')
        print(f'로그인한 사용자는 {names[session]}님 입니다.')
        return
    else:
        user_id = input('아이디 : ')
        user_pw = input('비밀번호 : ')

    if user_id in ids:
        idx = ids.index(user_id)
        if not active[idx]:
            print('비활성화/차단된 계정입니다.')
            return
        else:
            if user_pw == pws[idx]:
                session = idx
                print(f'{names[session]}님 환영합니다.')
                print(f'{roles[idx]}권한을 가지고 있습니다.')
            else:
                print('잘못된 비밀번호입니다.')
    else:
        print('존재하지 않는 아이디입니다.')

def member_logout():
    #print('로그아웃 함수로 진입')

    global session #전역변수 common

    if session is None:
        print('로그인을 하지 않았습니다.')
        return

    else: #2번에서 로그인을 했으니 이제 3번 로그아웃을 눌렀을 때 로그아웃을 하겠냐고 물어보고
        print(f'{names[session]}님께서 로그인하신 상태입니다.')
        logout_id = input("로그아웃을 하시겠습니까?(y/n) : ")
        if logout_id == 'y':
            session = None
            print('로그아웃이 완료되었습니다.')
        else:
            print('로그아웃을 취소합니다.')


def member_modify():
    #print('회원정보 수정 함수로 진입')

    global session

    if session is None:
        print('로그인 후 이용해주세요.')
        return


    else:
        print('회원정보 수정')
        print(f'{names[session]}님의 현재 회원정보를 불러옵니다.')
        print(f'아이디 : {ids[session]} | 비밀번호 : {pws[session]}')
        print('---------------------------------------------------------')
        mo_id = input('새 아이디 : ')
        mo_pw = input('새 비밀번호 : ')

        if input('회원정보 수정을 완료하시겠습니까?(y/n) : ') == 'y':
            ids[session] = mo_id
            pws[session] = mo_pw
            print('---------------------------------------------------------')
            print('회원정보 수정을 완료했습니다.')
            print('수정된 아이디와 비밀번호를 확인합니다.')
            print(f'아이디 : {ids[session]} | 비밀번호 : {pws[session]}')
        else:
            print('회원정보 수정을 취소합니다.')


def member_delete():
    #print('회원 탈퇴/비활성화 함수로 진입')

    global session

    if session is None:
        print('로그인 후 이용해주세요.')
        return

    else:
        if roles[session] == 'admin':
            print(f'현재 {names[session]}님의 관리자 계정입니다.')
            self_del_id = input('''본인 탈퇴를 진행하시려면 (y)를
회원 강제 탈퇴를 하시려면 (n)을 눌러주세요. : ''')

            if self_del_id == 'y':
                print('회원 탈퇴')
                print(f'{names[session]}님의 현재 회원정보를 불러옵니다.')
                print(f'아이디 : {ids[session]} | 비밀번호 : {pws[session]}')
                print('---------------------------------------------------------')
                if input('회원 탈퇴를 진행하시겠습니까?(y/n) : ') == 'y':
                    ids.pop(session)
                    pws.pop(session)
                    names.pop(session)
                    roles.pop(session)
                    active.pop(session)
                    session = None
                    print('회원 탈퇴가 완료되었습니다.')

                else:
                    print('회원 탈퇴를 취소합니다.')

            elif self_del_id == 'n':
                del_id = input("강제로 삭제할 회원의 아이디를 입력해주세요. : ")

                if del_id in ids:
                    idx = ids.index(del_id)
                    print('회원 정보를 가져옵니다.')
                    print(f'이름 : {names[idx]} | 아이디 : {ids[idx]} | 비밀번호 : {pws[idx]}')
                    if input('해당 회원의 강제 탈퇴를 진행하시겠습니까?(y/n) : ') == 'y':
                        ids.pop(idx)
                        pws.pop(idx)
                        names.pop(idx)
                        roles.pop(idx)
                        active.pop(idx)
                        print('회원 퇄퇴가 완료되었습니다.')
                    else:
                        print('회원 탈퇴를 취소합니다.')

                else:
                    print('존재하지 않는 아이디입니다.')
            else:
                print('잘못된 입력입니다.')
        else:
            print('회원 탈퇴')
            print(f'{names[session]}님의 현재 회원정보를 불러옵니다.')
            print(f'아이디 : {ids[session]} | 비밀번호 : {pws[session]}')
            print('---------------------------------------------------------')
            if input('회원 탈퇴를 진행하시겠습니까?(y/n) : ') == 'y':
                ids.pop(session)
                pws.pop(session)
                names.pop(session)
                roles.pop(session)
                active.pop(session)
                session = None
                print('회원 탈퇴가 완료되었습니다.')
            else:
                print('회원 탈퇴를 취소합니다.')



def member_admin():
    #print('멤버 어드민 함수로 진입')


    global session

    if session is None:
        print('로그인 후 이용해주세요.')
        return

    else:
        if roles[session] == 'admin':
            print(f'현재 {names[session]}님의 관리자 계정입니다.')
            admin_menu()
            select = input('>>> : ')
            if select == '1':
                print('회원 암호 변경 메뉴입니다.')
                modify_id = input('암호를 변경 할 회원의 아이디를 입력해주세요. : ')
                if modify_id in ids:
                    idx = ids.index(modify_id)
                    print('해당 회원의 정보를 불러옵니다.')
                    print(f'이름 : {names[idx]} | 아이디 : {ids[idx]} | 비밀번호 : {pws[idx]}')
                    new_modify_pw = input('새 비밀번호 : ')
                    if input(f'{names[idx]}님의 비밀번호 수정을 완료하시겠습니까? (y/n) : ') == 'y':
                        pws[idx] = new_modify_pw
                        print('비밀번호 수정을 완료했습니다.')

                    else:
                        print('비밀번호 수정을 취소합니다.')
                else:
                    print('존재하지 않는 아이디입니다.')

            elif select == '2':
                print('블랙리스트 관리 메뉴입니다.')
                black_id = input('블랙리스트에 등록할 아이디를 입력해주세요. : ')
                if black_id in ids:
                    idx = ids.index(black_id)
                    active[idx] = False
                    print(f'{names[idx]}님이 블랙리스트에 등록되었습니다.')
                else:
                    print('블랙리스트 등록을 취소합니다.')

            elif select == '3':
                print('권한 부여 메뉴입니다.')
                right_id = input('권한을 부여할 회원의 아이디를 입력해주세요. : ')
                member_add_menu()
                if right_id in ids:
                    idx = ids.index(right_id)
                    choice_right = input('부여할 권한을 선택해주세요. : ')
                    if choice_right == '1':
                        roles[idx] = 'admin'
                    elif choice_right == '2':
                        roles[idx] = 'manager'
                    elif choice_right == '3':
                        roles[idx] = 'user'
                    else:
                        print('잘못된 입력입니다.')

                else:
                    print('권한 부여를 취소합니다.')

            elif select == '4':
                print('회원 전체 보기 메뉴입니다.')
                print(f'\t이름 \t아이디 \t비밀번호 \t권한')
                for i in range(len(names)):
                    print(f'이름: {names[i]} |아이디: {ids[i]} |비밀번호: {pws[i]} |권한: {roles[i]}')


            else:
                print('잘못된 입력입니다.')

        else:
            print('관리자만 이용 가능합니다.')

#----------------------기능에 대한 함수 생성 끝-------------------------------------

def main_manu():
    print(f'''
======엠비씨아카데미 회원관리 프로그램입니다.======
1. 회원가입   2. 로그인   3. 로그아웃
4. 회원정보 수정    5. 회원 탈퇴
6. 관리자 메뉴      9. 프로그램 종료
''')

def member_add_menu():
    print(f'''
-------회원 권한을 확인하세요.-------
1. 관리자 2. 팀장 3. 일반 사용자
''')

def admin_menu():
    print(f'''
-----------------관리자 메뉴입니다.------------------
1. 회원암호 변경   2. 블랙리스트 생성   
3. 회원 권한 부여  4. 회원 전체 보기
''')

#----------------------------------메뉴 함수 생성 끝----------------------------------

while run:
    main_manu()
    select = input('>>> : ')
    if select == '1':
        member_add()

    elif select == '2':
        member_login()

    elif select == '3':
        member_logout()

    elif select == '4':
        member_modify()

    elif select == '5':
        member_delete()

    elif select == '6':
        member_admin()

    elif select == '9':
        print('프로그램을 종료합니다.')
        run = False

    else:
        print('잘못된 입력입니다.')