# __all__ 내장 변수 :

# __init__.py 파일이 있는 상태에서
# from game.sound import * (하위 모든 것)
#           패키지
#echo.echo_test()
# Traceback (most recent call last):
#   File "<stdin>", line 1, in <module>
# NameError: name 'echo' is not defined
# echo라는 이름이 정의되지 않았다 라는 오류가 발생
# *을 사용하고 싶으면 2가지 해결방법 있음.
# 1. __init__.py 를 만들지 말것...! (패키지가 아님)
# 2. __init__.py __all__를 이용해서 제공할 것.

__all__ = ['echo'] # 변수에 리스트화 하여 모듈을 넣는다.
#           echo.py
# __all__이 의미하는 것은 sound 패키지 하위 모듈을 import할 목록임.

# 이때 착각하기 쉬운 건
# from game.sound.echo import *은 __all__에 상관 없이 import 됨.
# 이건            (모듈) 을 직접 호출해서 가능
# 위에 오류는 패키지만 호출했을 때 초기화를 해야해서 오류가 생기는것임.

#from game.sound import * 는 패키지를 *로 import해서 __init__에 영향을 받음.
#          패키지

