# 패키지 : 관련된 모듈(*.py)를 디렉토리로 묶어서 실행
# 대부분 히위 폴더 아래쪽에 관련 파일들을 모아서 관리한다.
# main.py
# __init__.py -> (패키지 관리용 : 이 패키지가 제공하는 API목록!!)
# -service 라는 하위 디렉토리
# __init__.py -> 패키지 관리용
# --MemberService.py
# --ScoreService.py
# --BoardService.py

# -domain 하위 디렉토리
# __init__.py -> (패키지 관리용)
# --Member.py
# --Score.py
# --Board.py

# -data 하위 디렉토리
# __init__.py -> (패키지 관리용)
# --member.txt
# --score.txt
# --board.txt

# __init__.py : 패키지와 관련된 설정이나 초기화 코드를 포함.
# 패키지 변수 및 함수를 정의
# 패지니 내 모듈을 미리 import 하면 하위 py파일을 한번에 import 할 수 있다.
from .graphic.render import render_test
#    .은 현재 폴더(디렉토리) / 위치 ..은 상위 폴더(디렉토리) 위치
#       폴더  .모듈             함수()



VERSION = 3.5 # 변수명을 대분자로 쓰면 상수 -> 즉, 변하지 않는 값

def print_version_info():
    print(f'이 게임의 버전은 {VERSION}입니다.')

# 패키지 초기화 : 패키지를 처음 불러올 때 -> import game
# 실행 되어야 하는 코드를 작성할 수 있다.
# 예를 들면 데이터베이스 접속용 코드 / 파일로드 코드~
print('게임 패지키를 실행합니다.')
print('패키지 초기화 중....')
print('데이터베이스를 연결합니다.......')
print('게임 접속 완료 -> 메뉴를 출력합니다.')


