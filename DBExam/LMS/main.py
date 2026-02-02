# 주 실행코드(메인메뉴 등을 관리한다....)

from LMS.service import *
from LMS.common.session import Session
from LMS.service.MemberService import MemberService


def main():
    #프로그램 시작할 떄 코드
    MemberService.load()
    run = True
    while run:
        print('''
        =============================
            MBC 아카데미 관리 시스템
        =============================
        1. 회원가입 2. 로그인 3. 로그아웃
        4. 회원관리
        5. 게시판 6. 성적관리 7. 상품몰
        9. 종료
        ''')
        member = Session.login_member
        if member is None:
            print('현재 로그인 상태가 아닙니다. ')

        else:
            print(f'{member.name}님 환영합니다.')

        sel = input('>>> ')
        if sel == '1':
            print('회원가입 서비스로 진입합니다.')
            MemberService.signup()
        elif sel == '2':
            print('로그인 서비스')
            MemberService.login()
        elif sel == '3':
            print('로그아웃 진행')
            MemberService.logout()
        elif sel == '4':
            print('회원관리 서비스')
        elif sel == '5':
            print('게시판 서비스')
        elif sel == '6':
            print('성적관리 서비스')
        elif sel == '7':
            print('상품몰 서비스')
        elif sel == '9':
            print('관리 시스템 종료')
            run = False

        else:
            print('잘못된 입력입니다.')
# main() 종료

if __name__ == '__main__':
    main()
