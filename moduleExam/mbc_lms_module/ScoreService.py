# 성적에 대한 crud를 구현
# 부메뉴와 함께 run()메서드를 진행

class ScoreService:
    def __init__(self):
        scores = []

    def  run(self):
        subrun = True
        while subrun:
            print('''
            ------------------------------------
            1. 성적 입력 (교수 전용)
            2. 성적 수정 (교수 전용)
            3. 성적 전체 보기 (교수 전용)
            4. 내 성적 보기
            
            9. 성적 관리 서비스 종료
            ''')

            subselect = input('>>> : ')
            if subselect == '1':
                print('성적 입력 메서드 호출')

            elif subselect == '2':
                print('성적 수정 메서드 호출')

            elif subselect == '3':
                print('성적 전체 보기 메서드 호출')

            elif subselect == '4':
                print('내 성적 보기 메서드 호출')

            elif subselect == '9':
                print('성적 관리 서비스 종료')
                subrun = False

            else:
                print('잘못된 입력입니다.')