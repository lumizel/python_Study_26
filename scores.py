# 성적 처리용 프로그램 개발.
from decorator import append

# Create : 성적입력
# Read : 성적보기
# Update : 성적수정
# Delete : 성적삭제

# 필요한 변수는?
sns = [] # 학번
names = [] # 이름
kors = [] # 국어점수
engs = [] # 영어점수
mats = []  # 수학점수
tots = [] # 총점 빈 배열
avgs = [] # 평균 빈 배열
grades = [] #  학점 빈 배열

menu = """
=======================
엠비씨 아카데미 성적처리
=======================

1. 성적 입력
2. 성적 보기
3. 성적 수정
4. 성적 삭제
5. 프로그램 종료

"""

run = True # 프로그램 실행 중!!

while run: # run 변수가 false 처리 될 때 까지 반복한다.
    # :  아래는 들여쓰기 4칸 정도 처리한다
    # 들여쓰기를 진행하면 하위 실행문이라 생각하면 됌.
    print(menu) # 콘솔창에 메뉴 출력
    select = input("(1~5) 값 입력 : ") # select 변수에 숫자를 넣는다.
    #               키보드로 입력받는 곳 앞쪽에 출력 메세지

    if select == "1" : # 키보드로 입력한 숫자가 1이면? = 대입 ==같냐 동등 비교
        print("학생의 성적을 입력합니다.") # 1일때 처리되는 부분
        sn = input("학번을 입력하세요. : ")
        name = input("이름을 입력하세요. : ")
        kor = int(input("국어 점수 : "))
        eng = int(input("영어 점수 : "))
        mat = int(input("수학 점수 : ")) # 키보드로 이용한 점수 입력
        #     키보드로 입력한 숫자는 문자로 인식됨으로 int로 감싸 계산용으로 변경함.

        print("입력한 정보를 확인합니다.")
       # print(" 학번 : " + sn)
       # print(" 이름 : " + name)
       # print(" 국어 : " + kor)
       # print(" 영어 : " + eng)
       # print(" 수학 : " + mat) # 키보드로 입력한 점수 확인
       # print에서 문자와 숫자가 같이 출력하려면 str로 변경해야 하지만
       # f 포멧팅은 {}안에 숫자든 문자든 상관없이 출력 가능하다.
        print(f"학번 : {sn}, 이름 : {name}, 국어 : {kor}, 영어 : {eng}, 수학 : {mat} ")

        if input("저장하려면 y : ") == "y": # 저장시 y 입력
            sns.append(sn)
            names.append(name)
            kors.append(kor)
            engs.append(eng)
            mats.append(mat) # 변수 뒤에 s는 배열(리스트)라고 생각
                             # 변수.append() 리스트 뒤에 값이 추가
            tot = kor + eng + mat
            tots.append(tot) # 입력 후 저장시 총점 계산하여 넣음
            avgs.append(tot/3)      # 입력 후 저장시 평균 계산하여 넣음

            # 미션 평균이 90점 이상 a, 80점 이상 b, 70점 이상 c, 나머지 f


            print("저장 완료")

        else:
            print("저장되지 않았습니다.")
            print("처음부터 다시 입력하세요.")


    elif select == "2" : # 키보드로 입력한 숫자가 2이면?
        print("학생들의 성적을 출력합니다.") # 2일때 처리되는 부분
        print("======================================")
        print("[성적 목록]")

        for i in range(len(sns)): # 리스트의 처음부터 끝까지 반복용
            #          len(sns) -> sns 리스트의 길이를 가져옴 -> 5(기본값)
            #    range(5) -> 0~5까지 증가(반복)
            # i in 5 -> i값에 0반복 1반복 2반복 3반복 4반복 5 끝  range(5) <- 0~4까지라
            # 결론 : i 값이 인덱스가 사용됌.

            #tots[i] = kors[i] + engs[i] + mats[i]
            # avgs[i] = tots[i] / 3
            # 오류발생으로 주석처리 -> 이유는? index out of range
            # 비어있는 리스트는 주소가 없다.
            # 해결방법은 : .append() 사용한다
            tot = kors[i] + engs[i] + mats[i]
            tots.append(tot)

            avg = tot/3
            avgs.append(avg)

            grade = ""

            # grades 미션.
            if avg >= 90:
                grade = "A"
            elif avg >= 80:
                grade = "B"
            elif avg >= 70:
                grade = "C"
            else:
                grade = "F"

            grades.append(grade)


            print("----------------------------------------------------------------------")
            print("학번 : " + sns[i] + "이름 : " + names[i])
            print("국어 : " + str(kors[i]) + " 영어 : " + str(engs[i]) + " 수학 : " + str(mats[i]))
            print("총점 : " + str(tots[i]) + " 평균 : " + str(avgs[i]))
            print("등급 : " + str(grades[i]))
            print("----------------------------------------------------------------------")


    elif select == "3" : # 키보드로 입력한 숫자가 3이면?
        print("학생의 성적을 수정합니다.") # 3일때 처리되는 부분
        # 등록된 학생의 점수를 가져온다.
        # 학번을 이용하여 학생을 찾는다.(학번은 기본키이다.)
        sn = input("수정할 학번 : ")

        if sn in sns: # sns 학번이 들어있는 리스트 in 안에 있는지
            print("학번이 있습니다")
            idx = sns.index(sn)  # 찾은 학번의 주소를 가져옴.
            print(f"이름 :{names[idx]}, 국어 : {kors[idx]}, 영어 : {engs[idx]}, 수학 : {mats[idx]}")

        # 등록된 학생의 점수를 수정한다.
            kors[idx] = int(input("수정할 국어 점수 : "))
            engs[idx] = int(input("수정할 영어 점수 : "))
            mats[idx] = int(input("수정할 수학 점수 : "))
        # 미션 수정된 값을 기준으로 총점과 평균과 등급을 다시 등록한다.
            tots[idx] = kors[idx] + engs[idx] + mats[idx]
            avgs[idx] = tots[idx]/3
            grades[idx] = grade
            print(f'총점 : {tots[idx]}, 평균 : {avgs[idx]}, 등급 : {grades[idx]}')



        else:
            print("학번이 없습니다.")
            print("처음으로 돌아갑니다.")


    elif select == "4" : # 키보드로 입력한 숫자가 4이면?
        print("학생의 성적을 삭제합니다.") # 4일때 처리되는 부분
        sn = input("삭제할 학번 : ")
        idx = sns.index(sn)  # 삭제 할 학번의 주소를 가져옴.
        print(f"학번 : {sns[idx]}, 이름 :{names[idx]}, 국어 : {kors[idx]}, 영어 : {engs[idx]}, 수학 : {mats[idx]}, 총점 : {tots[idx]}, 평균 : {avgs[idx]}")
        if input("삭제하려면 'y'를 눌러주세요. : ") == "y":
            sns.pop(idx)
            names.pop(idx)
            kors.pop(idx)
            engs.pop(idx)
            mats.pop(idx)
            tots.pop(idx)
            avgs.pop(idx)
            print("삭제 완료")
        else:
            print("삭제 취소")




    elif select == "5" : # 키보드로 입력한 숫자가 5이면?
        print("프로그램을 종료합니다.") # 5일때 처리되는 부분
        run = False # while 문을 정지하여 프로그램이 종료됌.

    else: # 1~5 값 이외 문자가 들어오면 처리용
        print("(1~5) 값을 입력해주세요")