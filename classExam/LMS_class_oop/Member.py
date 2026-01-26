# Member.py 는 각 회원에 자료를 담당한다.
# 웹프로그래밍에 백엔드에는 데이터베이스와 결합하는데
# MemberDTO, MemberVO라는 이름으로 사용된다.
# DTO는  (Data Transfer Object, 데이터 전송 객체)
# VO (Value Object, 값 그 자체)

# 회원 각각의 자료를 리스트가 아닌 변수에 담아 제공하려고 함.

class Member: # 클래스는 무조건 대문자로 시작..!
    def __init__(self,uid,pw,name,role = 'user', active = True):
        self.uid = uid       #id
        self.pw = pw        # 비번
        self.name = name    # 이름
        self.role = role    # 권한
        self.active = active # 활성화

    # 사용법은 member = Member() 클래스를 넣음 -> 객체를 생성하여 변수에 연결
    # 이름 -> member.id
    # 비번 -> member.pw

    #파일 저장용 문자열 변환
    def to_line(self):
        return f'{self.uid}|{self.pw}|{self.name}|{self.role}|{self.active}\n'

    # 사용법 member = Member()
    # member.to_line() -> kkw|1234|김기원|admin|True엔터
    # 메모장에 객체 기록용!

    # 파일에서 불러온 내용 객체처리
    @classmethod # 객체(self)가 아니라 클래스 자체를(cls) 다루는 메서드 정의
    def from_line(cls,line): # line : 메모장의 1줄 문자열
        uid,pw,name,role,active = line.strip().split('|')
        #     앞에 변수들에 넣음   <- 1줄 문자열 엔터 지우고 |로 나눠서

        return cls(uid, pw, name, role, active == "True")

    # 사용법 : m = Member(uid,pw,name,role,active) -> 권장하지 않음.(바로 넣는 방법)
    #             self를 이용하는 방법 (객체 변수)

    # 권장법 : m = Member.from_line(line) -> 객체 생성 책임을 클래스가 담당
    #             cls를 이용하는 방법 (클래스변수)

    # 면접시 물어보는 내용
    # 직렬화, 역직렬화
    # 직렬화(Serialization) : 객체 -> 저장 가능한 형태 (한줄로 만들어라)
    #      member.to_line()

    # 역직렬화(Deserialization) : 저장된 데이터 -> 객체 (@classmethod) (한줄로 된 데이터를 객체로)
    #     member.from_line(line)