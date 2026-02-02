class Score:
    def __init__(self,member_id,kor,eng,math,id=None):
        self.member_id = member_id
        self.kor = kor
        self.eng = eng
        self.math = math

    @property # 프로퍼티는 메서드지만, 변수처럼 사용 가능.
    def total(self): # Score.total() -> 계산됨.
        return self.kor+self.eng+self.math

    @property
    def avg(self):
        return round(self.total/3,2)

    @property
    def grade(self):
        avg = self.avg
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        else:
            return 'F'

    @classmethod
    def from_db(cls, row:dict) :
        if not row:
            return None

        return cls(
            id = row.get('id'),
            member_id = row.get('member_id'),
            kor = int(row.get('korean',0)),
            eng = int(row.get('english',0)),
            math = int(row.get('math',0))
            )