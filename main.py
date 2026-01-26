# 대부분 프로그래밍에서 1번이 되는(start) 파일을 main으로 만듦.
from IPython.core.events import post_run_cell

# 목표 : mbc 아카데미 lms프로그램을 만들어본다.
# 회원관리 : 시스템담당자, 교수, 행정직원, 학생, 손님, 학부모
# 성적관리 : 교수가 성적등록,수정
#           행정담당자가 학기마다 백업(이전->삭제)
#           학생은 개인성적일람, 성적출력
#           손님은 학교 소개 페이지 열람
#           학부모는 자녀학사관리
#게시판 : 회원제, 비회원제, 문의사항, Q/A

# 필요한 변수
run = True #메인 메뉴용 while
# subRun = True # 보조 메뉴용 while
session = None # 로그인한 사용자의 인덱스를 기억

# 필요한 리스트
# 회원에 대한 리스트
sns = [1] # 회원에 대한 번호
ids = ['kkw'] # id에 대한 리스트
pws = ['1234'] # 암호에 대한 리스트
groups = ['admin'] # 회원등급
# admin (관리자), stu(학생), guest(손님)


# 성적에 대한 리스트
pythonScore = [] #파이썬 점수들
dataBaseScore = [] #데이터베이스 점수들
wwwScore = [] #프론트 점수들
totalScore = [] # 총점들
avgScore = [] #평균들
gradeScore = [] #등급 들
stuIdx = [] # 학생의 인덱스(학번) -> 회원의 sns 연동

# 게시판에 대한 리스트
board_no = [] #게시물의 번호
board_title = [] #게시물 제목
board_content = [] #게시물 내용
board_writer = [] # 게시물 작성자 -> 회원의 sns 연동
board_pw = [] # 게시물 암호

#메뉴 구성
mainMenu = """
=====================================================
엠비씨아카데미 LMS에 오신걸 환영합니다.

1. 로그인(회원가입)
2. 성적관리
3. 게시판
4. 관리자메뉴

9. 프로그램 종료
"""

memberMenu = """
-----------------------------------------------------
회원관리 메뉴입니다.

1. 로그인
2. 회원가입
3. 회원수정
4. 회원탈퇴

9. 회원관리 메뉴 종료
"""

scoreMenu = """
------------------------------------------------------
성적관리 메뉴입니다.

1. 성적 입력(교수전용)
2. 성적 보기(개인용)
3. 성적 수정(교수전용)
4. 성적 백업(행정직원전용)

9. 성적관리 메뉴 종료
"""

boardMenu = """
-----------------------------------------------------
회원제 게시판 입니다.

1. 게시글 등록
2. 게시글 전체보기
3. 게시글 자세히보기
4. 게시글 수정
5. 게시글 삭제

9. 회원제 게시판 종료

"""

adminMenu = """
--------------------------------------------------------
관리자 메뉴입니다.

1. 회원목록
2. 회원강제삭제
9. 관리자 메뉴 종료

"""

# 주 실행문 구현
while run:
    print(mainMenu) #메인메뉴 출력용
    select = input(">>>") #사용자가 주메뉴선택 값을 select에 넣는다.

    if select == "1":
        print('로그인(회원가입)메뉴로 진입합니다.')
        subRun = True

        while subRun: #부메뉴 반복용
            print(memberMenu) # 회원관리 메뉴가 출력
            subSelect = input(">>>") # 회원 부메뉴 선택값을 subSelect에 넣음

            if subSelect == "1":
                print('로그인 메뉴로 진입합니다.')
                id = input("아이디 : ")
                pw = input('비밀번호 : ')

                if id in ids:
                    idx = ids.index(id)
                    if pws[idx] == pw :
                        session = idx
                        print(f'{ids[idx]}님 로그인 성공')
                    else:
                        print('잘못된 비밀번호입니다.')
                else:
                    print('존재하지 않는 아이디 입니다.')

            elif subSelect == "2":
                print('회원가입 메뉴로 진입합니다.')
                sn = input('학번 : ')

                id = input('신규 아이디 : ')
                if id in ids:
                    print('이미 존재하는 아이디 입니다.')
                    continue

                pw = input('비밀번호 : ')
                group = input('등급 (교수/학생) : ') #등급 변수를 어떻게 넣어야할까......


                print('입력한 정보를 확인합니다.')
                print(f'학번 : {sn} | 아이디 : {id} | 비밀번호 : {pw}')

                if input('가입하시겠습니까? (y/n) : ') == "y" :
                    sns.append(sn)
                    ids.append(id)
                    pws.append(pw)
                    groups.append(group)
                    print('회원가입 완료')

                else:
                    print('회원가입 취소')


            elif subSelect == "3":
                print('회원 수정 메뉴로 진입합니다.')
                if session is None:
                    print('로그인 후 이용 가능합니다.')
                    continue

                print('회원 정보 수정')
                print('1. 아이디 변경')
                print('2. 비밀번호 변경')

                choice = input(">>>")
                if choice == "1":
                    ids[session] = input('새 아이디 : ')
                elif choice == "2":
                    pws[session] = input('새 비밀번호 : ')
                else:
                    print('잘못된 메뉴를 선택하였습니다.')


            elif subSelect == "4":
                print('회원 탈퇴 메뉴로 진입합니다.')
                if session is None:
                    print('로그인 후 이용해주세요.')
                    continue

                print('내 정보')
                print(f'학번 : {sns[session]} | 아이디 : {ids[session]} | 비밀번호 : {pws[session]}')
                print('----------------------------------------------------------------------')
                if input('회원을 탈퇴하시겠습니까? (y/n)') == "y" :
                    sns.pop(session)
                    ids.pop(session)
                    pws.pop(session)
                    groups.pop(session)
                    print('회원 탈퇴가 완료되었습니다.')

                else:
                    print('회원 탈퇴를 취소합니다.')

            elif subSelect == "9":
                print('회원 관리 메뉴를 종료합니다.')
                subRun = False # 회원 while 종료

            else: # 1 2 3 4 9 말고 다른 키를 넣을 경우
                print('잘못된 메뉴를 선택하였습니다.')

    elif select == "2":
        print('성적 관리 메뉴입니다.')
        if session is None:
            print('로그인 후 이용 가능합니다.')
            continue

        subRun = True

        while subRun:
            print(scoreMenu)
            subSelect = input(">>>")

            if subSelect == "1":
                print('성적 입력 메뉴로 진입합니다.')
                if groups[session] == "교수" : # 로그인 세션이 교수일때 성적 입력 가능.
                    print('성적을 입력할 학생의 학번을 누르세요.')

                    sn = input("학생 학번 : ")
                    pyS = int(input("파이썬 성적 : "))
                    dBS = int(input("데이터베이스 성적 : "))
                    wS =  int(input("프론트 성적 : "))
                    tot = pyS + dBS + wS
                    avg = tot / 3


                    if sn in sns :
                        print(f'학번: {sn}| 파이썬: {pyS} | 데이터베이스: {dBS} |프론트: {wS}')
                        print(f'총점 : {tot} | 평균: {avg}')
                        if input("저장하려면 'y'를 누르세요. : ") == 'y' :

                            sns.append(sn)
                            pythonScore.append(pyS)
                            dataBaseScore.append(dBS)
                            wwwScore.append(wS)

                            print('저장 완료')

                        else:
                            print('저장 취소')

                else:
                    print("회원 등급 '교수'만 이용 가능합니다.")


            elif subSelect == "2":
                print('성적 보기 메뉴로 진입합니다.')
                if groups[session] == "학생": #학생 개인 성적 보기
                    sn = input('본인의 학번을 입력해주세요. : ')

                    idx = sns.index(sn)
                    if sn in sns :
                        print('-------------------------------------------------')
                        print(f'파이썬: {pythonScore[idx]}, 데이터베이스: {dataBaseScore[idx]}, 프론트: {wwwScore[idx]}')




            elif subSelect == "3":
                print('성적 수정 메뉴로 진입합니다.')

            elif subSelect == "4":
                print('성적 백업 메뉴로 진입합니다.')

            elif subSelect == "9":
                print('성적 관리 메뉴를 종료합니다.')
                subRun = False

            else:
                print('잘못된 메뉴를 선택하였습니다.')

    elif select == "3":
        print('회원제 게시판입니다.')
        if session is None:
            print('로그인 후 이용 가능합니다.')
            continue

        subRun = True

        while subRun:
            print(boardMenu)
            subSelect = input(">>>")

            if subSelect == "1":
                print('게시글 등록 메뉴입니다.')

                title = input("제목 : ")
                content = input("내용 : ")
                pw = input("게시글 암호 : ")
                writer = input("작성자 : ")
                print(f'제목 : {title} | 작성자 : {writer}')
                print(f'내용 : {content}')

                enter = input("게시글을 등록하려면 'y'를 누르세요. : ")
                if enter == 'y':
                    board_title.append(title)
                    board_content.append(content)
                    board_writer.append(pw)
                    board_writer.append(writer)

                    no = len(board_no) + 1
                    board_no.append(no)

                    print(f'{no}번의 게시글이 등록 되었습니다.')

                else:
                    print('게시글 등록을 취소합니다.')

            elif subSelect == "2":
                print('게시글 전체보기 메뉴입니다.')
                print('-------------------------------------------------------')
                print('번호\t 제목\t 작성자')
                if len(board_no) == 0:
                    print('등록된 게시글이 없습니다.')
                    continue

                for i  in range(len(board_no)):
                    print(f'{board_no[i]}\t {board_title[i]}\t {board_writer[i]}')


            elif subSelect == "3":
                print('게시글 자세히 보기 메뉴입니다.')
                bno = int(input("게시글 번호 : "))
                if bno in board_no:
                    idx = board_no.index(bno)

                    print('-------------------------------------------------------')
                    print(f'제목 : {board_title[idx]} | 작성자 : {board_writer[idx]}')
                    print(f'내용 : {board_content[idx]}')

                else:
                    print('해당번호에 게시글이 없습니다.')


            elif subSelect == "4":
                print('게시글 수정 메뉴입니다')
                upw = input('수정하시려는 게시글의 암호를 입력해주세요. :')
                if upw in board_pw:
                    print('암호를 확인했습니다.')
                    idx = board_pw.index(upw)
                    print('----------------------------------------------------')
                    print(f'제목 : {board_title[idx]}')
                    print(f'내용 : {board_content[idx]}')

                    board_title = input('새 제목: ')
                    board_content = input('새 내용: ')

                    print('수정이 완료되었습니다.')
                    print('----------------------------------------------------')
                    print(f'수정 후 제목: {board_title}')
                    print(f'수정 후 내용: {board_content}')

                else:
                    print('존재하지 않는 게시글 암호입니다.')


            elif subSelect == "5":
                print('게시글 삭제 메뉴입니다.')
                dpw = input('삭제하시려는 게시글의 암호를 입력해주세요. : ')
                if dpw in board_pw:
                    print('암호를 확인했습니다.')
                    idx = board_pw.index(dpw)
                    print('--------------------------------------------')
                    print(f'제목: {board_title[idx]} | 작성자: {board_writer[idx]}')
                    print(f'내용: {board_content[idx]}')

                    if input("삭제하시려면 'y'를 눌러주세요. : ") == "y":
                        board_title.pop(idx)
                        board_writer.pop(idx)
                        board_content.pop(idx)
                        board_pw.pop(idx)
                        board_no.pop(idx)
                        print('게시글 삭제가 완료되었습니다.')

                    else:
                        print('게시글 삭제를 취소합니다.')
                else:
                    print('존재하지 않는 게시글 암호입니다.')

            elif subSelect == "9":
                print('회원제 게시판을 종료합니다.')
                subRun = False

            else:
                print('잘못된 메뉴를 선택하셨습니다.')

    elif select == "4":
        print('관리자 메뉴입니다.')
        if session is None:
            print('로그인 후 이용 가능합니다.')
            continue

        subRun = True

        while subRun:
            print(adminMenu)
            subSelect = input(">>>")

            if subSelect == "1":
                if groups[session] == "admin" : # 등급이 관리자라면 진입
                    print('회원목록 메뉴로 진입합니다.')
                    print('-------------------------------------------------')
                    print('회원번호\t 아이디\t 비밀번호\t 등급')

                    for i in range(len(sns)):
                        print(f'{sns[i]}\t {ids[i]}\t {pws[i]}\t {groups}') # 회원 목록 보기
                else:
                    print('관리자가 아닙니다.')

            elif subSelect == "2":
                if groups[session] == "admin" :
                    print('회원 강제 삭제 메뉴로 진입합니다.')
                    delete_sn = input('삭제할 회원의 번호를 입력하세요. : ')

                    if delete_sn in sns:
                        print('회원번호를 확인했습니다.')
                        idx = sns.index(delete_sn)
                        print('-----------------------------------------------------------------')
                        print(f'회원번호: {sns[idx]}|아이디: {ids[idx]}|비밀번호: {pws[idx]}|등급: {groups[idx]}')

                        if input("회원의 계정을 삭제하시려면 'y'를 눌러주세요. : ") == "y":
                            sns.pop(idx)
                            ids.pop(idx)
                            pws.pop(idx)
                            groups.pop(idx)

                            print('삭제 완료')

                        else:
                            print('삭제 취소')
                    else:
                        print('잘못된 회원번호입니다.')

            elif subSelect == "9":
                print('관리자 메뉴를 종료합니다.')
                subRun = False

            else:
                print('잘못된 메뉴를 선택하셨습니다.')


    elif select == "9":
        print('엠비씨 아카데미 LMS를 종료합니다.')
        run = False

    else:
        print('잘못된 메뉴를 선택하셨습니다.')