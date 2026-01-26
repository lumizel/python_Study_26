from testExam.common import Session
from testExam.service import *


def main():
    MemberService.load()

    run = True
    while run:

        print('''
=========================================
           회원 관리 프로그램

1. 회원가입 2. 로그인 3. 로그아웃
4. 내 정보 수정. 5. 회원 탈퇴
6. 관리자 메뉴    9. 종료
''')

        sel = input('>>> : ')
        if sel == '1': MemberService.signup()
        elif sel == '2': MemberService.login()
        elif sel == '3': MemberService.logout()
        elif sel == '4': MemberService.modify()
        elif sel == '5': MemberService.delete()
        elif sel == '6': MemberService.addmin_menu()
        elif sel == '9':
            print('프로그램 종료')
            run = False
        else:
            print('잘못된 입력입니다.')


if __name__ == '__main__':
    main()