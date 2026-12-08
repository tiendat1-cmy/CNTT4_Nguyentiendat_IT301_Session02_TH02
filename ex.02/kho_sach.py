SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    return [book[:] for book in SAMPLE_BOOKS]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_book(book):
    return f"{book[0]} | {book[1]} | tồn {book[2]} | {money(book[3])}"


def parse_positive(text, message):
    if not isinstance(text, str):
        raise ValueError(message)
    text = text.strip()
    if not text.isdigit() or int(text) <= 0:
        raise ValueError(message)
    return int(text)


def _clean_text(value, message):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(message)
    return value.strip()


def stock_summary(books):
    book_count = len(books)
    total_quantity = sum(book[2] for book in books)
    total_value = sum(book[2] * book[3] for book in books)
    return book_count, total_quantity, total_value


def find_book(books, code):
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    for book in books:
        if book[0].strip().upper() == normalized_code:
            return book
    return None


def add_stock(book, qty_text):
    quantity = parse_positive(qty_text, "Số lượng phải là số nguyên dương")
    book[2] += quantity
    return book[2]


def add_book(books, code, title, price_text, qty_text):
    clean_code = _clean_text(code, "Mã sách không được để trống").upper()
    if find_book(books, clean_code) is not None:
        raise ValueError(f"Mã sách {clean_code} đã có trong kho")

    clean_title = _clean_text(title, "Tên sách không được để trống")
    price = parse_positive(price_text, "Giá bán phải là số nguyên dương")
    quantity = parse_positive(qty_text, "Số lượng phải là số nguyên dương")
    book = [clean_code, clean_title, quantity, price]
    books.append(book)
    return book


def sell_book(books, code, qty_text):
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    book = find_book(books, normalized_code)
    if book is None:
        raise ValueError(f"Mã sách {normalized_code} không có trong kho")

    quantity = parse_positive(qty_text, "Số lượng phải là số nguyên dương")
    if quantity > book[2]:
        raise ValueError(f"Không đủ sách: còn {book[2]} cuốn")
    book[2] -= quantity
    return book


def top_stock(books, k):
    ranked_books = sorted(
        enumerate(books),
        key=lambda item: (-item[1][2], item[0]),
    )
    return [book for _, book in ranked_books[:max(0, k)]]