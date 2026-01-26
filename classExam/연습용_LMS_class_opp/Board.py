class Board:
    def __init__(self,no,title,writer,content,pw,like=0,view=0):
        self.no = no # 게시글 번호
        self.title = title # 게시글 제목
        self.writer = writer # 글쓴이
        self.content = content # 내용
        self.pw = pw # 게시글 수정 암호
        self.like = like # 좋아요
        self.view = view  # 조회수

    def to_line(self):
        return f'{self.no}|{self.title}|{self.writer}|{self.content}|{self.pw}|{self.like}|{self.view}\n'

    @classmethod
    def from_line(cls,line):
        no,title,writer,content,pw,like,view = line.strip().split('|')
        return cls(no,title,writer,content,pw,like,view)