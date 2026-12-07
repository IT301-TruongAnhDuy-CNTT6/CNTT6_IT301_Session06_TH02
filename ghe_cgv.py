import re

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    if type(rows) is not int or type(cols) is not int:
        raise ValueError("Kích thước phòng không hợp lệ")
    if not 1 <= rows <= 26 or not 1 <= cols <= 30:
        raise ValueError("Kích thước phòng không hợp lệ")
    return [["." for _ in range(cols)] for _ in range(rows)]


def make_sample_hall():
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")

    seat = text.strip().upper()
    if re.fullmatch(r"[A-Z][0-9]+", seat) is None:
        raise ValueError("Ghế không hợp lệ")

    row_index = ord(seat[0]) - ord("A")
    col_index = int(seat[1:]) - 1

    if row_index < 0 or row_index >= len(hall):
        raise ValueError("Ghế ngoài phòng chiếu")
    if col_index < 0 or col_index >= len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")

    return row_index, col_index


def book(hall, text):
    row_index, col_index = parse_seat(hall, text)
    seat = f"{chr(65 + row_index)}{col_index + 1}"

    if hall[row_index][col_index] == "X":
        raise ValueError(f"Ghế {seat} đã có người đặt")

    hall[row_index][col_index] = "X"
    return seat


def cancel(hall, text):
    row_index, col_index = parse_seat(hall, text)
    seat = f"{chr(65 + row_index)}{col_index + 1}"

    if hall[row_index][col_index] == ".":
        raise ValueError(f"Ghế {seat} chưa được đặt")

    hall[row_index][col_index] = "."
    return seat


def free_count(hall):
    total = len(hall) * len(hall[0])
    available = sum(row.count(".") for row in hall)
    return available, total


def find_block(hall, k):
    if type(k) is not int or k < 1 or k > 10:
        return None

    for row_index, row in enumerate(hall):
        consecutive = 0
        for col_index, seat in enumerate(row):
            if seat == ".":
                consecutive += 1
            else:
                consecutive = 0

            if consecutive == k:
                start_col = col_index - k + 1
                start_seat = f"{chr(65 + row_index)}{start_col + 1}"
                end_seat = f"{chr(65 + row_index)}{col_index + 1}"
                return start_seat, end_seat

    return None
