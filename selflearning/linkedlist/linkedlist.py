class Node:
    def __init__(self, value: any):
        self.value = value
        self.next = None

    def set_next(self, new_next) -> None:
        self.next = new_next

    def get_next(self):
        return self.next

    def get_value(self) -> any:
        return self.value

class LinkedList:
    def __init__(self) -> None:
        self.head = None

    def get_head(self) -> type[Node]:
        return self.head

    def set_head(self, new_head: type[Node]) -> None:
        self.head = new_head
