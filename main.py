from lab1.lab_code import CircularDoublyLinkedList


def main():
    cdlist = CircularDoublyLinkedList()
    for number in [4, 2, 10, 14, 22]:
        cdlist.append_element(number)
    K = 11
    result = cdlist.get_elements(K)
    print(f'Просуммированные элементы:{result}')


if __name__ == '__main__':
    main()
