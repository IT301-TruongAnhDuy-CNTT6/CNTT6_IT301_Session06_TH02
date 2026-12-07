# PHÂN TÍCH VÀ THIẾT KẾ - CGV SEAT MAP CLI

## 1. Input và Output của từng chức năng

### Chức năng 1: Xem sơ đồ ghế

**Input:** Không có.

**Output:** Sơ đồ phòng chiếu; dấu `.` là ghế trống, dấu `X` là ghế đã đặt; số ghế còn trống và tổng số ghế.

Với phòng mẫu 5 hàng x 10 ghế, có 6 ghế được đặt sẵn, kết quả là `Còn trống 44/50 ghế`.

### Chức năng 2: Đặt ghế

**Input:** Tên ghế, ví dụ `C5`; chấp nhận chữ thường và khoảng trắng ở đầu/cuối.

**Output:** Đặt thành công in `Đã đặt ghế C5.`

Các trường hợp lỗi:
- Ghế đã có người đặt: `Lỗi: Ghế C5 đã có người đặt`.
- Sai cấu trúc như `5B`, `CC5` hoặc chuỗi rỗng: `Lỗi: Ghế không hợp lệ`.
- Ngoài phòng như `F1`, `A11`, `A0`: `Lỗi: Ghế ngoài phòng chiếu`.

### Chức năng 3: Hủy ghế

**Input:** Tên ghế cần hủy.

**Output:** Hủy thành công in `Đã hủy ghế C5.`

Các trường hợp lỗi:
- Ghế đang trống: `Lỗi: Ghế C5 chưa được đặt`.
- Tên ghế sai định dạng: `Lỗi: Ghế không hợp lệ`.
- Ghế ngoài phòng chiếu: `Lỗi: Ghế ngoài phòng chiếu`.

### Chức năng 4: Tìm ghế ngồi cùng nhau

**Input:** Số người `k`, là số nguyên từ 1 đến 10.

**Output:** Nếu tìm thấy, in `Gợi ý: <ghế đầu> đến <ghế cuối>`. Nếu không tìm thấy, in `Không còn đủ ghế liền nhau.`

Nếu nhập số không thuộc 1–10 hoặc không phải số nguyên, in `Lỗi: Số người phải là số nguyên từ 1 đến 10`.

Thuật toán duyệt từng hàng từ A trở đi, trong mỗi hàng duyệt từ trái sang phải. Biến đếm số ghế trống liên tiếp được tăng khi gặp `.` và đặt lại bằng 0 khi gặp `X`. Khi biến đếm bằng `k`, trả về khối ghế đầu tiên.

Các trường hợp biên:
- `k = 3`: phòng mẫu tìm được `A5` đến `A7`.
- `k = 10`: tìm được toàn bộ hàng B, từ `B1` đến `B10`.
- `k = 11`: không hợp lệ trong giao diện nhập.
- Không có đủ ghế liền nhau: trả về `None`.

### Chức năng 5: Thoát

**Input:** Lựa chọn `5`.

**Output:** In `Chúc quý khách xem phim vui vẻ!` và kết thúc vòng lặp.

Nếu lựa chọn không phải số từ 1 đến 5, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiển thị menu lại.

## 2. Luồng hoạt động

1. Gọi `make_sample_hall()` để tạo phòng 5 hàng x 10 ghế và đặt các ghế mẫu.
2. Hiển thị menu và nhận lựa chọn.
3. Thực hiện chức năng tương ứng: xem sơ đồ, đặt ghế, hủy ghế, tìm khối ghế hoặc thoát.
4. Với thao tác đặt/hủy, gọi hàm nghiệp vụ và bắt `ValueError` để in lỗi; chương trình không dừng.
5. Với chức năng tìm khối, kiểm tra `k` là số nguyên từ 1 đến 10 trước khi gọi `find_block()`.
6. Nếu chưa chọn thoát, quay lại menu.

## 3. Lỗi tham chiếu khi tạo list hai chiều

### Cách tạo sai

```python
hall = [["."] * 3] * 2
```

Sơ đồ tham chiếu:

```text
hall ──┬──> hàng 0 ──┐
       └──> hàng 1 ──┴──> cùng một list [".", ".", "."]
```

Kiểm chứng:

```python
hall = [["."] * 3] * 2
print(hall[0] is hall[1])
```

Kết quả là `True`. Khi gán `hall[0][1] = "X"`, phần tử ở cột thứ hai của cả hai hàng cùng thay đổi vì hai hàng tham chiếu đến cùng một list.

### Cách tạo đúng

```python
hall = [["." for _ in range(cols)] for _ in range(rows)]
```

Sơ đồ tham chiếu:

```text
hall ──┬──> hàng 0 ──> list riêng [".", ".", "."]
       └──> hàng 1 ──> list riêng [".", ".", "."]
```

Kiểm chứng:

```python
hall = [["." for _ in range(3)] for _ in range(2)]
print(hall[0] is hall[1])
```

Kết quả là `False`. Khi thay đổi `hall[0][1]`, hàng 1 không bị ảnh hưởng.

## 4. Công thức chuyển tên ghế thành chỉ số

Với tên ghế `C5`:

```text
row_index = ord("C") - ord("A") = 2
col_index = int("5") - 1 = 4
```

Kết quả là `(2, 4)`, vì chỉ số list bắt đầu từ 0.

Công thức tổng quát:

```python
row_index = ord(seat[0]) - ord("A")
col_index = int(seat[1:]) - 1
```

Trước khi truy cập list, cần kiểm tra định dạng tên ghế và giới hạn hàng/cột.

## 5. Độ phức tạp thuật toán

Ký hiệu `R` là số hàng, `C` là số ghế mỗi hàng.

| Hàm | Độ phức tạp thời gian | Giải thích |
|---|---|---|
| `make_hall` | `O(R * C)` | Tạo R list, mỗi list có C ghế. |
| `parse_seat` | `O(L)` | Kiểm tra và chuyển đổi chuỗi tên ghế có độ dài L; với giới hạn phòng, có thể xem là `O(1)`. |
| `book` | `O(1)` | Kiểm tra và cập nhật một ô sau khi phân tích tên ghế. |
| `cancel` | `O(1)` | Kiểm tra và cập nhật một ô sau khi phân tích tên ghế. |
| `free_count` | `O(R * C)` | Duyệt toàn bộ các ô để đếm ghế trống. |
| `find_block` | `O(R * C)` | Mỗi hàng được duyệt đúng một lượt, dừng sớm nếu tìm thấy. |

`free_count` và `find_block` chỉ dùng một lượng bộ nhớ phụ không đổi, nên có độ phức tạp bộ nhớ phụ `O(1)`. Hàm `make_hall` cần `O(R * C)` bộ nhớ để lưu sơ đồ ghế.
