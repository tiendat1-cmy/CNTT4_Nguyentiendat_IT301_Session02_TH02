from kho_sach import make_books, money, format_book, stock_summary, find_book, add_stock, add_book, sell_book, top_stock


def show_menu():
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books(books):
    if not books:
        print("Kho sách đang trống.")
        return

    for index, book in enumerate(books, start=1):
        print(f"{index}. {format_book(book)}")

    book_count, total_quantity, total_value = stock_summary(books)
    print(
        f"Tổng: {book_count} đầu sách, {total_quantity} cuốn, "
        f"trị giá {money(total_value)}"
    )


def receive_menu(books):
    code = input("Mã sách: ")
    book = find_book(books, code)
    if book is not None:
        print(f"Mã đã có: {book[1]} (tồn {book[2]}).")
        quantity_text = input("Số lượng nhập thêm: ")
        try:
            new_quantity = add_stock(book, quantity_text)
            print(f"Đã cộng thêm sách. Tồn mới: {new_quantity}.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        return

    title = input("Tên sách: ")
    price_text = input("Giá bán (đồng): ")
    quantity_text = input("Số lượng nhập: ")
    try:
        book = add_book(books, code, title, price_text, quantity_text)
        print(f"Đã thêm sách mới {book[0]}. Kho có {len(books)} đầu sách.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def sell_menu(books):
    code = input("Mã sách: ")
    quantity_text = input("Số lượng bán: ")
    try:
        book = sell_book(books, code, quantity_text)
        print(f"Đã bán. {book[1]} còn {book[2]} cuốn.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def top_menu(books):
    if not books:
        print("Kho sách đang trống.")
        return

    print("Top 3 sách tồn nhiều nhất:")
    for index, book in enumerate(top_stock(books, 3), start=1):
        print(f"{index}. {format_book(book)}")


def main():
    books = make_books()
    actions = {
        "1": lambda: show_books(books),
        "2": lambda: receive_menu(books),
        "3": lambda: sell_menu(books),
        "4": lambda: top_menu(books),
    }
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break
        if choice not in actions:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue
        actions[choice]()


if __name__ == "__main__":
    main()