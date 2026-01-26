import os

class MemberManager:
    def __init__(self,file_name='members.txt'):
        self.file_name = file_name
        self.members = []
        self.session = None
        self.load.members()


    def load_members(self):
        self.members = [] 
        if not os.path.exists(self.file_name):
            self.save_members()
            return

        with open(self.file_name,'r', encoding='utf=8') as f:
            for line in f:
                data = line.strip().split('|')
                data[4] = True if data[4] == 'True' else False
                self.members.append(data)

    def save_members(self):
        with open(self.file_name,'w', encoding='utf=8') as f:
            for member in self.members:
                f.write(f'{member[0]}|{member[1]}|{member[2]}|{member[3]}|{member[4]}\n')

    def member_add(self):
        print('회원가입 메뉴')
        uid = input('아이디 : ')

        for member in self.members:
            if member[0] == uid:
                print('이미 존재하는 아이디입니다.')
                return

        pw = input('비번 : ')
        name = input('이름 : ')

        print('1. admin 2. manager 3. user')
        selrole = input('>>> : ')
        role = 'user'

        if selrole == '1':
            selrole = 'admin'

        elif selrole == '2':
            selrole = 'manager'

        self.members.append([uid,pw,name,role,True])
        self.save_members()
        print('회원가입 완료')

    def member_login(self):
        print('로그인 메뉴')
        uid = input('아이디 : ')
        pw = input('비번 : ')

        for i,m in enumerate(self.members):
            if m[0] == uid:
                if m[4] == False:
                    print('비활 계정')
                    return

                if m[1] == pw:
                    self.session = i
                    print(f'{m[2]}님 로그인 성공')

                    if m[3] == 'admin':
                        self.member_admin()
                    return

                else:
                    print('비밀번호 오류')

        print('존재하지 않는 아이디입니다.')

    def member_admin(self):
        print('관리자 메뉴')
        print("1. 비밀번호 변경")
        print("2. 블랙리스트")
        print("3. 권한 변경")
        print("0. 종료")

        sel = input('>>> : ')
        uid = input('대상 아이디 : ')

        for m in self.members:
            if m[0] == uid:
                if sel == '1':
                    m[2] = input('새 비번: ')
                elif sel == '2':
                    m[4] = False
                elif sel == '3':
                    m[3] = input('admin|manager|user : ')
                self.save_members()
                print('관리자 작업 완료')
                return
        print('대상 없음')

    def member_logout(self):
        self.session = None
        print('로그아웃 완료')

    def member_modify(self):
        if self.session == None:
            print('로그인 후 이용가능')
            return

        print('정보 수정')
        print('1. 이름 변경')
        print('2. 비번 변경')

        sel = input('>>> : ')

        if sel == '1':
            self.members[self.session][2] = input('새 이름 : ')
        elif sel == '2':
            self.members[self.session][1] = input('새 비번 : ')

        self.save_members()
        print("수정 완료")

    def member_delete(self):
        if self.session == None:
            print('로그인 후 이용')
            return
        print('회원 탈퇴 메뉴')
        print('1. 회원 탈퇴')
        print('2. 비활성화')

        sel = input('>>> : ')

        if sel == '1':
            self.members.pop(self.session)
        elif sel == '2':
            self.members[self.session][4] = False

        self.session = None
        self.save_members()
        print('처리 완료')

    def main_menu(self):
        print('''
====== 회원 관리 프로그램 class기반 =====
1. 회원가입
2. 로그인
3. 로그아웃
4. 회원정보 수정
5. 회원 탈퇴
9. 종료
''')

    def run(self):
        while True:
            self.main_menu()
            sel = input('>>> : ')
            if sel == '1':
                self.member_add()
            elif sel == '2':
                self.member_login()
            elif sel == '3':
                self.member_logout()
            elif sel == '4':
                self.member_modify()
            elif sel == '5':
                self.member_delete()
            elif sel == '9':
                break
            else:
                print('잘못된 선택입니다.')

app = MemberManager
app.run()
