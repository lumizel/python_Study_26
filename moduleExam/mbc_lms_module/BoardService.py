# 게시판에 대한 crud를 구현
# 부메뉴와 함께 run()메서드를 진행


class BoardService:
    def __init__(self):
        boards = []

    def run(self):
        subrun = True
        while subrun:
            print('''
            -----------------------------------
            1. 게시글 등록
            2. 게시판 전체 보기
            3. 게시글 자세히 보기
            4. 게시글 수정
            5. 게시글 삭제
            
            9. 게시판 서비스 종료
            ''')

            subSelect = input('>>> : ')
            if subSelect == '1':
                print('게시글 등록 메서드 호출')

            elif subSelect == '2':
                print('게시판 전체 보기 메서드 호출')

            elif subSelect == '3':
                print('게시글 자세히 보기 메서드 호출')

            elif subSelect == '4':
                print('게시글 수정 메서드 호출')

            elif subSelect == '5':
                print('게시글 삭제 메서드 호출')

            elif subSelect == '9':
                print('게시판 서비스 종료')
                subrun = False

            else:
                print('잘못된 입력입니다.')

