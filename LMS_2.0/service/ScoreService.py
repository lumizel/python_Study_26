from LMS.common import Session # 로그인한 member 객체
from LMS.domain import Score # 성적 객체

class ScoreService:

    @classmethod
    def load(cls):
        conn = Session.get_connection()
        # 세션객체에 있는 db연결 메서드를 실행하고 conn 변수에 넣음
        try:
            with conn.cursor() as cursor:
                # 커서객체는 db 연결 성공시 연결정보를 가지고 있음
                cursor.execute("SELECT COUNT(*) as cnt FROM scores")
                #     sql 실행
                count = cursor.fetchone()['cnt']
                # 실행결과 1개를 가져와 count 변수에 넣음.
                print(f'시스템: 현재 등록된 성적 수는 {count}개입니다.')

        except:
            print('ScoreServie.load() 실행 오류 발생...')
        finally:
            conn.close() # db연결 정보를 닫는다.

    @classmethod
    def run(cls):
        cls.load() # 바로 위에 만든 몇명의 성적이 기입되었다 뜬다..ㅇㅇㅇ
        if not Session.is_login():
            print('로그인 후 이용가능합니다.')
            return

        member = Session.login_member
        while True:
            print('=========성적 관리 시스템=============')
            # 1. 관리자 매니저 메뉴
            if member.role in ('admin','manager'):
                print('1. 학생 성적  입력/수정')
            # 2. 공용 메뉴
            print('2. 내 성적 조회')

            # 관리자 전용 메뉴
            if member.role == 'admin':
                print('3. 전체 성적 현황 (JOIN)')

            print('0. 뒤로가기')

            sel = input('>>> : ')

            if sel == '1'and member.role in ('admin','manager'):
                cls.add_score() # 점수 추가하는 클래스
            elif sel == '2':
                cls.view_my_score() # 본인 점수를 확인하는 클래스
            elif sel == '3' and member.role == 'admin':
                cls.view_all() # 관리자 일때만 전체 성적 조회 가능한 클래스
            elif sel == '0':
                break

    @classmethod
    def add_score(cls): # 관리자나 매니저나 사용
        target_uid = input('성적 입력할 학생 아이디 : ')
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                #1.학생 존재 확인
                # 부모 테이블에 자료가 있어야 자식 테이블에 자료를 넣는다.
                cursor.execute("SELECT id,name FROM members WHERE uid = %s",(target_uid,))
                student = cursor.fetchone() # 멤버스 테이블에 uid가 있으면 트루

                if not student: # 폴스일때 처리
                    print(f'{target_uid}학생을 찾을 수 없음')
                    return # 객체가 있으면 아래 접수 입력 실행

                # 2. 점수 입력
                kor = int(input('국어 : '))
                eng = int(input('영어 : '))
                math = int(input('수학 : '))

                #3. score 객체를 생성 (여기서 파이썬의 @프로펄티가 계산됨)
                temp_score = Score(member_id=student['id'],kor=kor,eng=eng,math=math)

                # 4. db 저장 (객체의 프로퍼티 값을 sql에 전달)
                cursor.execute("SELECT id FROM scores WHERE member_id = %s", (student['id'],))
                # 학생의 점수가 있으면?
                if cursor.fetchone(): # 있으면 트루 없으면 폴스
                    #update 로직
                    sql = '''
                        UPDATE scores \
                        SET korean = %s, \
                            english = %s, \
                            math = %s \
                            total = %s,\
                            average = %s \
                            grade = %s
                        WHERE member_id = %s \
                        '''

                    cursor.execute(sql,(
                        temp_score.kor, temp_score.eng, temp_score.math,
                        temp_score.total,temp_score.avg,temp_score.grade,
                        student['id']
                        ))
                else: # 기존에 성적이 없으면 실행되는 문
                    sql = '''
                        INSERT INTO scores (member_id, korean, english, math, total, average,grade)
                        VALUES (%s,%s,%s,%s,%s,%s,%s) \
                    '''

                    cursor.execute(sql,(
                        student['id'], temp_score.kor, temp_score.eng, temp_score.math,
                        temp_score.total,temp_score.avg,temp_score.grade,
                    ))

                conn.commit() # 컴밋은 db에 저장
                print(f'{student["name"]} 학생의 성적 저장 완료')

        finally:
            conn.close()


    @classmethod
    def view_my_score(cls):
        member = Session.login_member # 로그인한 맴버 객체
        conn = Session.get_connection() # db 연결 객체
        try:
            with conn.cursor() as cursor: # 연결 성공시 트루 실패는 폴스
                # 로그인한 사람의 pk(id)로 성적 조회
                sql = 'SELECT * FROM scores WHERE member_id = %s'
                cursor.execute(sql, (member.id,))
                data = cursor.fetchone() # 맴버의 db 정보가 있음

                if data: # 데이터가 있으면
                    s = Score.from_db(data) #dict 타입의 객체를 s에 넣음
                    # 도메인 클래스의 __init__에는 uid 정보가 없음으로 정보를 활용해 출력
                    cls.print_score(s,member.uid) # 콘솔에 보기 좋게 출력할려고 프린트 스코어란 클래스를 만듦...ㅇㅇ
                else:
                    print('등록된 성적이 없습니다.')

        finally:
            conn.close()

    @classmethod
    def view_all(cls):
        print('\n [전체 성적 목록 - JOIN 결과]')
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                # members 와 scores 를 조인하여 아이디(uid)와 성적을 함께 가져옴.
                sql = '''
                SELECT m.uid, s.* FROM scores s \
                JOIN members m ON s.member_id = m.id \
                '''

                cursor.execute(sql)
                datas = cursor.fetchall()

                for data in datas:
                    s = Score.from_db(data)
                    cls.print_score(s,data['uid'])

        finally:
            conn.close()

    @classmethod
    def print_score(cls, s, uid): # 개인 성적 출력과 전체 성적 출력도 가능하게 만듬(메서드 : 동작 -> 재활용가능)
        # 도메인 모델에 계산 로직이(@property) 있으므로 s.total,s.avg 등을 그대로 사용
        print(
            f'ID:{uid:<10} |'
            f'국어:{s.kor:>3} 영어:{s.eng:>3} 수학{s.math:>3} |'
            f'총점:{s.total:>3} 평균:{s.avg:>3} | 등급:{s.grade}'
        )

