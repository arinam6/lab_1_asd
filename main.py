from lab1.lab_code import CircularDoublyLinkedList


def main():
    cdlist = CircularDoublyLinkedList()

    while True:
        print('\nВведите команду: "добавить", "удалить", "показать", "выход"')
        command = input().strip().lower()
        if command == 'добавить':
            try:
                value = int(input('Введите число для добавления: '))
                cdlist.append_element(value)
                print(f'Добавлен элемент {value}')
            except ValueError:
                print('Введите корректное число.')
        elif command == 'удалить':
            try:
                value = int(input('Введите число для удаления: '))
                if cdlist.delete_element(value):
                    print(f'Удалён элемент {value}')
                else:
                    print(f'Элемент {value} не найден.')
            except ValueError:
                print('Введите корректное число.')
        elif command == 'показать':
            try:
                K = int(input('Введите значение K: '))
                result = cdlist.get_elements(K)
                print(f'Просуммированные элементы: {result}')
            except ValueError:
                print('Введите корректное число.')
        elif command == 'выход':
            break
        else:
            print('Неизвестная команда.')


if __name__ == '__main__':
    main()
