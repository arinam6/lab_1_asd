class Element:
    def __init__(self, data):
        self.data = data
        self.previous = None
        self.next = None


class CircularDoublyLinkedList:
    def __init__(self):
        self.head = None

    def append_element(self, data):
        new_element = Element(data)
        if not self.head:
            self.head = new_element
            new_element.next = new_element
            new_element.previous = new_element
        else:
            tail_element = self.head.previous
            tail_element.next = new_element
            new_element.previous = tail_element
            new_element.next = self.head
            self.head.previous = new_element

    def delete_element(self, data):
        if not self.head:
            return False
        current = self.head
        while True:
            if current.data == data:
                if current.next == current:
                    self.head = None
                else:
                    current.previous.next = current.next
                    current.next.previous = current.previous
                    if current == self.head:
                        self.head = current.next
                return True
            current = current.next
            if current == self.head:
                break
        return False

    def get_elements(self, K):
        if not self.head:
            return []
        sum = 0
        current_element = self.head
        result = []
        while True:
            sum += current_element.data
            result.append(current_element.data)
            if sum >= K:
                break
            current_element = current_element.next
            if current_element == self.head:
                break
        return result
