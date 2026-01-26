# 주 실행 코드로 주메뉴를 담당한다.
# 외부 모듈을 호출해서 연동한다.
import MemberService # 회원 관리용 클래스
import ScoreService # 학생 점수 관리용 클래스
import BoardService # 게시판 관리용 클래스
import ItemService # 상품 관리용 클래스
run = True

def main():
    run = True
    while run:
        print(f'''
=====================================================
        엠비씨 아카데미 LMS 서비스 입니다.
1. 회원 관리
2. 성적 관리
3. 자료 게시판
4. 교보재관리
5. 장바구니
6. 취업용 게시판

9. 종료
''')
        select = input('>>> : ')
        if select == '1':
            print('회원 관리 서비스로 진입합니다.')
            # 회원 서비스 클래스 호출용 코드
            MemberService.MemberService().run()
            #import명      클래스명          메서드


            print('회원 관리 서비스를 종료합니다.')

        elif select == '2':
            print('성적 관리 서비스로 진입합니다.')
            # 성적 서비스 클래스 호출용 코드
            ScoreService.ScoreService().run()

            print('성적 관리 서비스를 종료합니다.')

        elif select == '3':
            print('자료 게시판 서비스로 진입합니다.')
            # 자료 게시판 클래스 호출용 코드
            BoardService.BoardService().run()

            print('자료 게시판 서비스를 종료합니다.')

        elif select == '4':
            print('교보재 관리 서비스로 진입합니다.')
            # 교보재 관리 클래스 호출용 코드

            print('교보재 관리 서비스를 종료합니다.')

        elif select == '5':
            print('교수 전용 서비스로 진입합니다.')
            # 교수 전용 클래스 호출용 코드

            print('교수 전용 서비스를 종료합니다.')

        elif select == '6':
            print('취업용 게시판 서비스로 진입합니다.')
            # 취업용 게시판 클래스 호출용 코드

            print('취업용 게시판 서비스를 종료합니다.')

        elif select == '9':
            print('엠비씨 LMS 서비스를 종료합니다.')
            run = False

        else:
            print('잘못된 번호 입력입니다.')
            print('다시 입력하세요.')

if __name__ == '__main__':
    # 여러 파일을 호출하기 때문에 main일때만 main()메서드를 실행.
    main() # 위에 만든 main 함수를 실행한다.

