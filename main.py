from library import Library


def print_menu():
    print("\n===== МОЯ БИБЛИОТЕКА =====")
    print("1. Добавить книгу")
    print("2. Показать все книги")
    print("3. Взять книгу")
    print("4. Вернуть книгу")
    print("5. Выход")


def main():
    library = Library()

    while True:
        print_menu()
        choice = input("Выберите пункт меню (1-5): ").strip()

        if choice == "1":
            title = input("Введите название книги: ")
            author = input("Введите автора книги: ")
            year_raw = input("Введите год выпуска: ").strip()

            try:
                year = int(year_raw)
            except ValueError:
                print("Ошибка: год выпуска должен быть целым числом.")
                continue

            print(library.add_book(title, author, year))

        elif choice == "2":
            print("\n--- Список книг ---")
            for line in library.show_books():
                print(line)

        elif choice == "3":
            title = input("Введите название книги, которую хотите взять: ")
            print(library.borrow_book(title))

        elif choice == "4":
            title = input("Введите название книги, которую хотите вернуть: ")
            print(library.return_book(title))

        elif choice == "5":
            print("До свидания! Работа программы завершена.")
            break

        else:
            print("Неверный пункт меню. Введите число от 1 до 5.")


if __name__ == "__main__":
    main()
