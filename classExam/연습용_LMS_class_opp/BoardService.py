import os

from Board import Board


class BoardService:
    def __init__(self): #file_name = 'boards.txt'):
        self.boards = []
        # self.file_name = file_name
        # self.no_count = 1  # 다음에 부여할 게시글 번호 초기값
        # self.load_boards()

    def run(self):
        run = True
        while run:
            self.main_menu()
            sel = input('>>> : ')

            if sel == '1': self.board_add()
            elif sel == '2': self.board_read()
            elif sel == '3': self.board_detail_read()
            elif sel == '4': self.board_modify()
            elif sel == '5': self.board_delete()
            elif sel == '9': run = False
            else:
                print('잘못 입력하셨습니다.')

    def main_menu(self):
        print('''
========회원 게시판 서비스입니다.========
1. 게시글 등록
2. 게시판 전체보기
3. 게시글 자세히 보기
4. 게시글 수정
5. 게시글 삭제

9. 게시판 종료
''')

    def board_add(self):
        print('\n[게시글 등록')
        title = input('제목 : ')
        writer = input('글쓴이 : ')
        content = input('내용 : ')
        pw = input('수정 암호 : ')
        no = len(self.boards)+1
        self.boards.append(Board(no,title, writer, content, pw))
        # like 좋아요, view 조회수 0으로 설정하기 - append 활용해서....
        # self.no_count += 1
        print('게시글 등록 완료')


    def board_read(self):
        print('\n[게시글 전체 보기]')
        print("-------------------------------------------------")
        print("번호\t 제목\t 작성자\t 조회수\t ")
        print("-------------------------------------------------")

        if  len(self.boards) == 0:
            print('등록된 게시글이 없습니다.')
            return

        for board in self.boards:
            print(f'{board.no}\t{board.title}\t{board.writer}\t{board.view}')


    def board_detail_read(self):
        print('\n[게시글 자세히 보기]')
        if  len(self.boards) == 0:
            print('등록된 게시글이 없습니다.')
            return

        no = int(input('게시글 번호를 입력해주세요. : '))

        board = self.find_boards(no)

        if board == None:
            print('존재하지 않는 게시글')
            return

        if board.no == no:
            board.view +=1
            print(f'번호: {board.no}\t제목: {board.title}\t글쓴이: {board.writer}')
            print(f'조회수: {board.view}\t좋아요: {board.like}')
            print(f'내용: \n{board.content}')
            print('-'*30)

            sel = input('좋아요. (y/n) : ')
            if sel == 'y':
                board.like +=1
            else:
                print('좋아요 취소')


    def board_modify(self):
        print('\n[게시글 수정하기]')
        no = int(input('수정할 게시글의 번호를 입력해주세요: '))

        board = self.find_boards(no)

        if board == None:
            print('존재하지 않는 게시글입니다.')
            return

        pw = input('수정할 게시글의 암호를 입력해주세요. : ')


        if board == None:
            print('존재하지 않는 게시글')
            return

        if board.pw == pw:
            print('1. 제목 수정')
            print('2. 내용 수정')
            sel = input('>>> : ')
            if sel == '1':
                board.title = input('새 제목 : ')
                print('제목 수정 완료')
            elif sel == '2':
                board.content = input('새 내용 : ')
                print('내용 수정 완료')
            else:
                print('잘못된 입력입니다.')

        else:
            print('잘못된 암호')


    def board_delete(self):
        print('\n[게시글 삭제하기]')

        no = int(input('삭제할 게시글의 번호를 입력해주세요: '))


        board = self.find_boards(no)

        if board == None:
            print('존재하지 않는 게시글입니다.')
            return

        pw = input('삭제할 게시글의 암호를 입력해주세요. : ')


        if board == None:
            print('존재하지 않는 게시글')
            return

        if board.pw == pw:
            sel = input('게시글을 삭제하시겠습니까? (y/n) : ')
            if sel == 'y':
                self.boards.remove(board)
                print('삭제 완료')

    def find_boards(self, no):
        for board in self.boards:
            if board.no == no:
                print(board.title , '게시글을 찾았습니다.')
                return board

        return None

    # def load_boards(self):
    #     if not os.path.exists(self.file_name):
    #         self.save_boards()
    #         return
    #
    #     self.boards = []
    #     with open(self.file_name, 'r',encoding='utf-8') as f:
    #         for line in f:
    #             self.boards.append(Board(int(line)))