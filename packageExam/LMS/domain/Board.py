class Board:
    def __init__(self,no,title,content,writer,active=True,like=0,view=0):
        self.no = no
        self.title = title
        self.content = content
        self.writer = writer
        self.active = active
        self.like = like
        self.view = view


    def to_line(self):
        return f"{self.no}|{self.title}|{self.content}|{self.writer}|{self.active}"

    @staticmethod
    def from_line(line):
        no,title,content,writer,active = line.strip().split('|')
        return Board(
            no = int(no),
            title = title,
            content = content,
            writer = writer,
            active = active == 'True'
        )

