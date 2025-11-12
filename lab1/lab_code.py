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
