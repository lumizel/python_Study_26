class Item:
    def __init__(self,uid,name,price,quantity):
        self.uid = uid
        self.name = name
        self.price = price
        self.quantity = quantity

    def to_line(self):
        return f"{self.uid}|{self.name}|{self.price}|{self.quantity}"

    @staticmethod
    def from_line(line):
        uid,name,price,quantity = line.strip().split('|')
        return Item(
            uid = uid,
            name = name,
            price = int(price),
            quantity = int(quantity)
        )