import os

from testExam.domain import Member
from testExam.common import Session

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
FILE_PATH = os.path.join(BASE_DIR, ".", "data", "member.txt")

class MemberService:
    members = []

    @classmethod
    def load(cls):
        cls.members = []
        if not os.path.exists(FILE_PATH):
            cls.save()
            return
        with open(FILE_PATH, 'r',encoding='utf-8') as f:
            for line in f:
                cls.members.append(Member.from_line(line))

    @classmethod
    def save(cls):
        with open(FILE_PATH, 'w', encoding='utf-8') as f:
            for member in cls.members:
                f.write(member.to_line() + '\n')

    @classmethod
    def signup(cls):
        print('\n[회원가입]')
        uid = input('아이디 : ')
        for member in cls.members:
            if uid == member.uid:
                print('이미 존재하는 아이디입니다.')
                return

        while True:
            pw = input('암호 : ')
            if len(pw) < 4 :
                print('암호는 4자 이상 숫자,문자 혼합해서 작성해주세요.')
                continue

            break

        name = input('이름 : ')
        print('회원 가입 완료')
        cls.members.append(Member(uid, pw, name))
        cls.save()

    @classmethod
    def login(cls):
        uid = input('아이디 : ')
        pw = input('암호 : ')

        for member in cls.members:
            if member.uid == uid:
                if member.active == False:
                    print('비활성화 된 계정입니다.')
                    return

                if member.pw == pw:
                    Session.login_member = member
                    print(f'{member.name}님께서 로그인하셨습니다. | 권한:{member.role}')
                    return
                else:
                    print('잘못된 암호입니다.')
                    return

        print('존재하지 않는 아이디입니다.')

    @classmethod
    def logout(cls):
        if Session.is_login() == False :
            print('로그인 후 이용가능합니다.')
            return

        Session.logout()
        print('로그아웃 완료')

    @classmethod
    def modify(cls):
        if Session.is_login() == False :
            print('로그인 후 이용가능합니다.')
            return

        member = Session.login_member

        print('\n[내 정보 수정]')

        print('1. 이름 변경')
        print('2. 암호 변경')
        sel = input('>>> : ')

        if sel == '1':
            member.name = input('새 이름 : ')
            cls.save()
            print(f'이름 변경 완료 | 이름: {member.name}')

        elif sel == '2':
            member.pw = input('새 암호 : ')
            cls.save()
            print(f'암호 변경 완료 | 암호: {member.pw}')

        else:
            print('잘못된 입력입니다.')
            return

    @classmethod
    def delete(cls):
        if Session.is_login() == False :
            print('로그인 후 이용가능합니다.')
            return

        if Session.is_admin():
            print('관리자는 회원 탈퇴가 불가능합니다.')
            return

        member = Session.login_member
        print('\n[회원 탈퇴]')
        print('1. 회원 탈퇴')
        print('2. 비활성화')
        sel = input('>>> : ')
        if sel == '1':
            if input('탈퇴하시겠습니까?(y/n) : ') == 'y':
                cls.members.remove(Session.login_member)
                Session.logout()
                cls.save()
                print('회원 탈퇴 완료')
            else:
                print('탈퇴 취소')

        elif sel == '2':
            if input('비활성화 하시겠습니까?(y/n) : ') == 'y':
                member.active = False
                Session.logout()
                cls.save()
                print('비활성화 완료')
            else:
                print('비활성화 취소')

        else:
            print('잘못된 입력입니다.')

    @classmethod
    def addmin_menu(cls):
        if Session.is_login() == False :
            print('로그인 후 이용 가능합니다.')
            return

        if not Session.is_admin()  :
            print('관리자만 이용 가능합니다.')
            return

        while True:
            print('''
===================================
            관리자 메뉴
1. 회원 전체보기 2. 회원 자세히 보기
3. 블랙리스트   4. 블랙리스트/비활성화 해지
9. 관리자 메뉴 종료
''')
            sel = input('>>> : ')

            if sel == '1':
                for member in cls.members:
                    print(member)

            elif sel == '2':
                uid = input('회원의 아이디를 입력하세요. : ')
                for member in cls.members:
                    if uid == member.uid:
                        print(f'이름:{member.name} | 권한:{member.role}')
                        print(f'아이디:{member.uid} |  활성화:{member.active}')
                        print(f'암호: {member.pw}')

            elif sel == '3':
                uid = input('대상 아이디를 입력하세요. : ')
                for member in cls.members:
                    if uid == member.uid:
                        member.active = False
                        cls.save()
                        print('블랙리스트 등록 완료')

            elif sel == '4':
                uid = input('대상 아이디를 입력하세요. : ')
                for member in cls.members:
                    if uid == member.uid:
                        member.active = True
                        cls.save()
                        print('해지 처리 완료')

            elif sel == '9':
                print('관리자 메뉴 종료')
                return
            else:
                print('잘못된 입력입니다.')