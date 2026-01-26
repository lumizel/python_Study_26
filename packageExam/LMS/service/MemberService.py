import os

from packageExam.LMS.common import Session
from packageExam.LMS.domain import Member

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, '..', 'data', 'member.txt')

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
        with open(FILE_PATH, 'w',encoding='utf-8') as f:
            for member in cls.members:
                f.write(member.to_line() + '\n')

    @classmethod
    def login(cls):
        print('\n[로그인]')
        uid = input('아이디 : ')
        pw = input('비번 : ')

        for member in cls.members:
            if member.uid == uid:
                if not member.active:
                    print('비활성화 계정입니다.')
                    return

                if member.pw == pw:
                    Session.login(member)
                    print(f'{member.name}님 로그인 성공 ({member.role})')
                    print(member)
                    return
                else:
                    print('비밀번호가 틀렸습니다.')
                    return
        print('존재하지 않는 아이디입니다.')

    @classmethod
    def logout(cls):
        if not Session.is_login():
            print("로그인 상태가 아닙니다.")
            return

        Session.logout()  # common = None
        print("로그아웃 완료")

    @classmethod
    def signup(cls):
        print('\n[회원가입]')
        uid = input('아이디 : ')

        if any(member.uid == uid for member in cls.members):
            print('중복된 아이디입니다.')
            return

        pw = input('비번 : ')
        name = input('이름 : ')
        member = Member(uid, pw, name)
        cls.members.append(member)
        cls.save()

        print('회원가입 완료')

    @classmethod
    def modify(cls):
        if not Session.is_login():
            print('로그인 후 이용')
            return

        member = Session.login_member
        print('''
        [내정보 수정]
        1. 이름 변경
        2. 비밀번호 변경
''')
        sel = input('>>> : ')
        if sel == '1':
            print('\n[이름변경]')
            member.name = input('새 이름 : ')

        elif sel == '2':
            print('\n[비번 변경]')
            member.pw = input('새 비번 : ')

        else:
            print('잘못된 입력입니다.')
            return

        cls.save()
        print('수정 완료')

    @classmethod
    def delete(cls):
        if not Session.is_login():
            print('로그인 후 이용')
            return

        member = Session.login_member
        print('''
        [회원 탈퇴]
        1. 회원 탈퇴
        2. 회원 비활성화
''')
        sel = input('>>> : ')
        if sel == '1':
            print('\n[회원 탈퇴]')
            cls.members.remove(member)
            Session.logout()
            cls.save()
            print('회원 탈퇴 완료')

        elif sel == '2':
            print('\n[비활성화]')
            Member.active = False
            Session.logout()
            cls.save()
            print('비활성화 완료')

        else:
            print('잘못된 입력입니다.')
            return

    @classmethod
    def admin_menu(cls):
        if not Session.is_login() or not Session.login_member.is_admin():
            print('관리자만 이용 가능')
            return

        while True:
            print('''
    [관리자 메뉴]
    1. 회원 전체 보기
    2. 권한 변경
    3. 블랙리스트 처리
    4. 블랙리스트/비활 해지
    0. 뒤로가기
''')
            sel = input('>>> : ')
            if sel == '1':
                cls.list_members()
            elif sel == '2':
                cls.change_role()
            elif sel == '3':
                cls.black_member()
            elif sel == '4':
                cls.reactive()
            elif sel == '0':
                break

    @classmethod
    def list_members(cls):
        print('회원 전체 목록')
        for member in cls.members:
            print(member)

    @classmethod
    def change_role(cls):
        uid = input('대상 아이디 : ')
        for member in cls.members:
            if member.uid == uid:
                member.role = input('admin/manager/user : ')
                cls.save()
                print('권한 변경 완료')
                return
        print('회원 없음')

    @classmethod
    def black_member(cls):
        uid = input('대상 아이디 : ')
        for member in cls.members:
            if member.uid == uid:
                member.active = False
                cls.save()
                print('블랙리스트 처리 완료')
                return
        print('회원 없음')

    @classmethod
    def reactive(cls):
        uid = input('대상 아이디 : ')
        for member in cls.members:
            if member.uid == uid:
                member.active = True
                cls.save()
                print('활성화 완료')
                return

        print('회원 없음')
