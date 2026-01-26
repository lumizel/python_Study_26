# Member 객체를 crud 기능을 넣는다.
# 메뉴 구현
# 텍스트 파일 처리 파일 읽기 저장
# 회원 가입 로그인 로그아웃 회원 수정 회원 탈퇴
import os

from P_Member import P_Member
# 사용법 - member = Member() -> 객체 생성
#         member.필드/메서드 = ???

class P_MemberService:
    def __init__(self, file_name = 'members.txt'):
        # 클래스가 생성할 때 초기값 관리
        self.file_name = file_name
        self.members = []
        self.session = None
        self.load_members()

    def run(self):
        run = True
        while run:
            self.main_menu()

            sel = input('>>> : ')

            if sel == '1': self.member_add()
            elif sel == '2': self.member_login()
            elif sel == '3': self.member_logout()
            elif sel == '4': self.member_modify()
            elif sel == '5': self.member_delete()
            elif sel == '9': run=False
            else:
                print('잘못 입력하셨습니다.')

    def load_members(self): # 파일에서 메모리로 불러온다.
        if not os.path.exists(self.file_name): # 맨 위에 import os
            self.save_members()
            return

        self.members = [] # 메모리에남은 값을 초기화
        with open(self.file_name,'r',encoding='utf-8') as f:
            for line in f:
                self.members.append(P_Member.from_line(line))
                #                   Member 객체에 .from_line() 메서드 실행
                #                           1줄을 가져와 클래스로 만듦
                #   members 리스트 뒤에 추가

    def main_menu(self):
        print('''
========회원 관리 프로그램 (Member 객체 기반)========
1. 회원가입
2. 로그인
3. 로그아웃
4. 회원정보수정
5. 회원탈퇴

9. 종료
        ''')

    def member_add(self):
        print('\n[회원가입]')
        uid = input('아이디 : ')

        if self.find_member(uid):
            print('이미 존재하는 아이디')
            return

        pw = input('비번 : ')
        name = input('이름 : ')
        role = 'user'

        self.members.append(P_Member(uid,pw,name,role))
        #                   Member 클래스에 init 메서드로 바로 들어가서 객체를 생성
        self.save_members()
        self.load_members()
        print('회원가입 완료')

    def member_login(self):
        print('\n[로그인]')
        uid = input('아이디 : ')
        pw = input('비번 : ')

        member = self.find_member(uid)
        if not member:
            print('존재하지 않는 아이디')
            return
        if not member.active:
            print('비활성화 계정')
            return
        if member.pw == pw:
            self.session = member
            print(f'{member.name}님 로그인 성공 ({member.role})')

            if member.role == 'admin':
                self.member_admin()
        else:
            print('비밀번호 오류')

    def member_logout(self):
        print('\n[로그아웃]')
        # print(f'{member.uid} | ({member.role})')
        # print(f'{member.name}님 로그아웃 하시겠습니까?')
        # sel = input('>>> : (y/n)')
        # if sel == 'y':
        self.session = None
        print('로그아웃 완료')
        # else:
        #     print('로그아웃 취소')

    def member_modify(self):
        print('\n[회원 정보 수정]')
        print('1. 이름 변경')
        print('2. 비번 변경')

        sel = input('>>> : ')
        if sel == '1':
            print('[이름 변경]')
            self.session.name = input('새 이름 : ')
            print(f'이름 변경 완료 | {self.session.name}')
        elif sel == '2':
            print('[비번 변경]')
            self.session.pw = input('새 비번 : ')
            print(f'비번 변경 완료 | {self.session.pw}')

        else:
            print('잘못된 입력입니다.')

    def member_delete(self):
        print('\n[회원 탈퇴]')
        print('1. 회원 탈퇴')
        print('2. 비활성화')

        sel = input('>>> : ')
        if sel == '1':
            print('[회원 탈퇴]')
            self.members.remove(self.session)
            self.save_members()
            self.session = None
            print('회원 탈퇴 완료')

        elif sel == '2':
            print('[비활성화]')
            self.session.active = False
            self.session = None
            print('비활성화 완료')

        else:
            print('처리 취소')


    def save_members(self):
        with open(self.file_name,'w',encoding='utf-8') as f:
            for member in self.members:
                f.write(member.to_line())

    def find_member(self,uid):
        for member in self.members:
            if member.uid == uid:
                print(member.name , '님을 찾았습니다.')
                return member

        return None

    def member_admin(self):
        subrun = True
        while subrun:
            print('\n[관리자메뉴]')
            print(f'''
-------------------------------------------------------------------
1. 회원 리스트 조회 2. 비밀번호 변경 3. 블랙리스트 처리
4. 권한 변경       5. 블랙리스트/비활성화 해제
                 9. 종료
''')
            sel = input('>>> : ')

            if sel == '1':
                self.show_member_list()

            elif sel == '2':
                uid = input('대상 아이디')
                member = self.find_member(uid)
                if member:
                    member.pw = input('새 비번 : ')
                    self.save_members()
                    print('변경 완료')

                else:
                    print('회원 정보 없음')

            elif sel == '3':
                uid = input('대상 아이디')
                member = self.find_member(uid)
                if member:
                    member.active = False
                    self.save_members()
                    print('블랙리스트 처리 완료')

            elif sel == '4':
                uid = input('대상 아이디 : ')
                member = self.find_member(uid)
                if member:
                    member.role = input('1. admin | 2. manager | 3. user : ')
                    self.save_members()
                    print('권한 변경 완료')

            elif sel == '5':
                uid = input('대상 아이디 : ')
                member = self.find_member(uid)
                if member:
                    member.active = True
                    self.save_members()
                    print('해제 처리 완료')
            elif sel == '9':
                subrun = False
                print('관리자 프로그램 종료')

            else:
                print('잘못된 입력입니다.')


    def show_member_list(self):
        print('\n[회원 목록]')
        print('-'*60)
        print(f"{'ID':10} {'이름':10} {'권한':10} {'상태'}")
        print('-' * 60)

        for member in self.members:
            status = '활성' if member.active else '비활성'
            print(f'{member.uid:10} {member.name:10} {member.role:10} {status}')
            #                                                          활/비활
        print('-' * 60)

