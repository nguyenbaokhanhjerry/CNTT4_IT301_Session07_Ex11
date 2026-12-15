# Phân tích và thiết kế: sắp xếp lại danh sách phát

## 1. Input / Output

| Chức năng                               | Đầu vào (kiểu dữ liệu)                                                                                                                   | Trả về khi hợp lệ                                                                           | Trả về trong các bẫy                                                                                                                                                       |
| --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `add_song(code, title)`                 | code: chuỗi mã bài; title: chuỗi tên bài. Mã được bỏ khoảng trắng hai đầu và chuyển thành chữ hoa; tên bài được bỏ khoảng trắng hai đầu. | Chuỗi Đã thêm: MÃ_BÀI - TÊN_BÀI                                                             | Nếu mã đã tồn tại: Bài MÃ_BÀI đã có trong danh sách phát                                                                                                                   |
| `insert_after(after_code, code, title)` | after_code: chuỗi mã bài mốc; code: chuỗi mã bài mới; title: chuỗi tên bài. Các chuỗi mã được chuẩn hóa như trên                         | Chuỗi Đã chèn: MÃ_BÀI - TÊN_BÀI (sau MÃ_MỐC)                                                | Nếu mã mới đã tồn tại thì trả thông báo trùng trước, kể cả khi không có bài mốc. Nếu không tìm thấy bài mốc (kể cả danh sách trống): Không tìm thấy bài MÃ_MỐC để chèn sau |
| `move_to_top(code)`                     | code: chuỗi mã bài cần đưa lên đầu, bỏ khoảng trắng hai đầu và chuyển thành chữ hoa                                                      | Chuỗi Đã đưa lên đầu: MÃ_BÀI - TÊN_BÀI                                                      | Nếu bài đã ở đầu: Bài MÃ_BÀI đã ở đầu danh sách phát. Nếu không tìm thấy bài hoặc danh sách trống: Không tìm thấy bài MÃ_BÀI trong danh sách phát                          |
| `to_lines()`                            | Không có                                                                                                                                 | List chuỗi, mỗi dòng có số thứ tự và thông tin bài hát, ví dụ 1. ZM001 - Bình minh trên phố | Nếu danh sách trống: [ Danh sách phát đang trống. ]                                                                                                                        |

## 2. Giải pháp

### insert_after: thứ tự gán hai liên kết, hình vẽ khi gán ngược thứ tự

Khi chèn node mới sau node mốc, cần gán theo thứ tự:

1. new_node.next = current.next: cho node mới trỏ đến node đứng sau bài mốc
2. current.next = new_node: cho bài mốc trỏ đến node mới

[current] ---> [new_node] ---> [B]

### move_to_top: node cần giữ khi duyệt, hình vẽ hai trường hợp (bài ở giữa, bài ở cuối)

Khi duyệt danh sách liên kết đơn, cần giữ hai biến:

current: node đang xét, cũng là node cần chuyển lên đầu nếu tìm thấy

previous: node đứng ngay trước current, dùng để nối lại danh sách sau khi gỡ node

Giữa:

Trước:
[head] ---> [previous] ---> [current] ---> [next] ---> ...

Sửa liên kết:
previous.next = current.next
current.next = head
head = current

Sau:
[current] ---> [head cũ] ---> ... ---> [previous] ---> [next] ---> ...

Cuối:

Trước:
[head] ---> [A] ---> [previous] ---> [current = tail] ---> None

Sửa liên kết:
previous.next = current.next
tail = previous
current.next = head
head = current

Sau:
[current] ---> [head cũ] ---> [A] ---> [previous = tail] ---> None

## 3. Mã giả

### insert_after

### move_to_top

## 4. Big-O thời gian (n là số bài)

| Chức năng      | Big-O | Lý do                                                                                                                                                     |
| -------------- | ----- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `add_song`     | O(n)  | Phải duyệt danh sách để kiểm tra mã bài đã tồn tại. Khi đã kiểm tra xong, nối node vào tail chỉ mất O(1)                                                  |
| `insert_after` | O(n)  | Duyệt một lần để kiểm tra trùng và có thể duyệt thêm một lần để tìm bài mốc. Hai lần duyệt vẫn có độ phức tạp O(n). Sửa liên kết và cập nhật tail là O(1) |
| `move_to_top`  | O(n)  | Tìm node và node đứng trước nó mất O(n). Khi đã tìm thấy, gỡ node và nối lên đầu chỉ mất O(1)                                                             |
| `to_lines`     | O(n)  | Phải duyệt qua tất cả n node để tạo các dòng kết quả                                                                                                      |

Trong `move_to_top`: phần tìm tốn ..., phần gỡ và nối tốn ...

So với list Python: danh sách liên kết đơn không phải dời hàng loạt phần tử khi chèn hoặc chuyển node; thao tác liên kết sau khi đã tìm được vị trí chỉ tốn O(1)
