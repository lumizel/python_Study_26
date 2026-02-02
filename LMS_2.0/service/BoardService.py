from LMS.common import Session # 로그인한 member 객체 ,db정보
from LMS.domain.Board import Board #oop 보드 객체

class BoardService:
    @classmethod
    def run(cls):
        if not Session.is_login():
            print('로그인 후 이용가능합니다.')
            return

        while True: # 보드 주메뉴
            print(f'\n======== mbc 게시판 ({Session.login_member.name})=======')
            cls.list_board()
            print('1. 글쓰기')
            print('2. 글 상세보기 (수정/삭제기능)')
            print('0. 뒤로가기')
            
            sel = input('>>> : ')
            if sel == '1':
                cls.write_board()
                
            elif sel == '2':
                cls.view_detail()

            elif sel == '0':
                break

    @classmethod
    def list_board(cls):
        print('\n' + '=' *60)
        print(f"{'번호':<5} | {'제목':<25} | {'작성자':<10} | {'작성일'}")
        print('-' * 60)

        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                #members 테이블과 조인하여 작성자 이름을 가져옴
                sql = '''
                select b.*, m.name
                from boards b
                join members m on b.member_id = m.id
                order by b.id desc \
                '''
                cursor.execute(sql)
                datas = cursor.fetchall()
                for data in datas:
                    # 날짜 형식 처리 (yyyy-mm-dd 형식으로 출력)
                    date_str = data['created_at'].strftime('%Y-%m-%d')
                    print(f"{data['id']:<5} | {data['title']:<25} | {data['name']:<10} | {date_str}")
        finally:
            conn.close()
        print('=' * 60)

    @classmethod
    def write_board(cls):
        print('\n -- 새 글 작성--')
        title = input('제목 : ')
        content = input('내용 : ')

        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                # created_at 은 db에서 자동으로 들어가므로 생략...
                sql = "insert into boards(member_id, title, content) values (%s, %s, %s)"
                cursor.execute(sql, (Session.login_member.id, title, content))
                conn.commit()
                print('새글 등록 완료')

        finally:
            conn.close()

    @classmethod
    def view_detail(cls):
        board_id = input('조회할 글 번호 : ')
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                sql = '''
                select b.*, m.name,m.uid
                from boards b
                join members m on b.member_id = m.id
                where b.id = %s
                '''
                cursor.execute(sql, (board_id,))
                data = cursor.fetchone()
                if not data:
                    print('존재하지 않는 게시글 번호입니다.')
                    return

                print('\n' + '*' * 40)
                print(f'제목: {data["title"]}')
                print(f'작성자: {data["name"]}')
                print(f'작성일: {data["created_at"]}')
                print('=' * 40)
                print(data['content'])
                print('*' * 40)

                # 본인이 쓴 글인 경우만 수정/삭제 노출
                if data['member_id']==Session.login_member.id:
                    print('1. 수정 2. 삭제 0. 목록')
                    sub_sel = input('>>> : ')
                    if sub_sel == '1':
                        cls.update_board(board_id)

                    elif sub_sel == '2':
                        cls.delete_board(board_id)

        finally:
            conn.close()

    @classmethod
    def update_board(cls, board_id):
        new_title = input('새제목 : ')
        new_content = input('새 내용 : ')
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                sql = "update boards set title = %s, content = %s where id = %s"
                cursor.execute(sql, (new_title, new_content, board_id))
                conn.commit()
                print('수정 완료')
        finally:
            conn.close()

    @classmethod
    def delete_board(cls, board_id):
        confirm = input('정말 삭제?(y/n) : ')
        if confirm.lower() != 'y': return
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                sql = 'delete from boards where id = %s'
                cursor.execute(sql, (board_id,))
                conn.commit()
                print('삭제 완료')

        finally:
            conn.close()



