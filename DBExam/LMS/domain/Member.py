# oop 기반에 Member 객체용

class Member:
    def __init__(self, id,uid,pw,name,role='user',active=True):
        self.id = id # db의 pk -> auto_increment 자동번호 생성
        self.uid = uid
        self.pw = pw
        self.name = name
        self.role = role
        self.active = active
        #사용법
        # member = Member('kkw','1234','김기원','user')
        # Member 객체를 member 변수에 넣음.

    @classmethod # self 대신 cls라는 객체를 사용 (주소대신 객체)
    def from_db(cls, row:dict):
        #            row:dict(타입 명시) -> 힌트
        # DictCursor로부터 전달받은 딕셔러니 데이터를 Member 객체로 변홥합니다.
        if not row: # cls로 전달된 값이 없으면
            return None # 논 처리

        return cls(# db에 있는 정보를 dict 타입으로 받아와 아이디에 넣음.
            id=row.get('id'), # id:2
            uid=row.get('uid'), # uid:kkw
            pw=row.get('password'), # db컬럼명이 password일 경우  password:1111
            name=row.get('name'), # name:김기원
            role=row.get('role'), # role:admin
            active=bool(row.get('active')) # active:1 -> True
        )

    def is_admin(self): # 롤이 어드민인지 확인하는 메서드
        return self.role == 'admin'

    def __str__(self): # member 객체를 문자열로 출력할 때 사용(테스트용)
        return f'{self.name} ({self.uid}) [{self.role}]'


