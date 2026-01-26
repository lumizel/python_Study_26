# 파이썬에 oop를 적용해본다.
# oop 객체 지향 프로그래밍 object oriented programming
# 은 현실세계의 객체 개념을 기반으로 데이터를 속성(데이터)와
# 행위(메서드)로 묶어 관리하고,
# 객체 간 상호작용을 통해 프로그램을 설계하는 프로그래밍 패러다임으로,
# 코드 재사용, 유지보수 용이성, 가독성 향상 등의 장점이 있
# 캡슐화, 상속, 다형성 등의 핵심 원칙을 갖음.

# 지금까지는 2차원 배열을 이용해서 인덱스로 데이터에 접근을 함.
# [0] 이곳에 무엇이 들어있는지 암기를 하고 [4] 무엇이 들어갈지?
# 메모장에 한줄로 되어있는 자료를 클래스로 만들면
# Member.name Member.id Member.pw 등으로 접글할 수 있다.

# Member.py는 개인의 객체 -> 변수와 게터/세터 등을 담당
#MemberService.py는 crud용 메서드들이 들어 있는 파일
# main.py 주 실행 코드

from P_MemberService import P_MemberService
# 외부파일(모듈) 가져와         클래스 연결

app = P_MemberService()
app.run()