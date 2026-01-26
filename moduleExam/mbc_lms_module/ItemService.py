# 게시판에 대한 crud를 구현
# 부메뉴와 함께 run()메서드를 진행



class BoardService:
    def __init__(self):
        items = []

    def run(self):
        subrun = True
        while subrun:
            print('''
            --------------------------------------
            1. 교보재 등록
            2. 교보재 전체보기
            3. 교보재 자세히 보기
            4. 교보재 수정
            5. 교보재 삭제
            
            9. 교보재 관리 서비스 종료
            ''')

            subSelect = input('>>> : ')
            if subSelect == '1':
                print('교보재 등록 메서드 호출')

            elif subSelect == '2':
                print('교보재 전체 보기 메서드 호출')

            elif subSelect == '3':
                print('교보재 자세히 보기 호출')

            elif subSelect == '4':
                print('')

            elif subSelect == '5':
                print('')

            elif subSelect == '9':
                print('')
                subrun = False

            else:
                print('')