# Phân tích và thiết kế: lịch sử xem Galaxy Play

Lịch sử là danh sách liên kết đôi có `head` trỏ mục cũ nhất, `tail` trỏ mục mới nhất và `size` đếm số node. Mỗi node có `prev` và `next`; danh sách không lưu các mục bằng list Python. Sức chứa tối đa là 6 mục.

## 1. Input / Output

| Chức năng | Input | Kết quả khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| Xem lịch sử | Chọn `1`, sau đó chọn thứ tự `1` hoặc `2` | `1`: in từ `tail` về `head` (mới nhất trước); `2`: in từ `head` đến `tail` (cũ nhất trước); in tiếp `<size> mục` | Chọn thứ tự khác `1`/`2`: `Lựa chọn không hợp lệ.` |
| Xem một phim | Chọn `2`; nhập chuỗi tên phim | Tên được bỏ khoảng trắng hai đầu, thêm cuối và thông báo `Đã ghi <tên> vào lịch sử.` | Rỗng hoặc dài hơn 40 ký tự: `Lỗi: Tên phim phải có từ 1 đến 40 ký tự`. Nếu đã có 6 mục, xóa mục cũ nhất và in thêm `Đã bỏ mục cũ nhất: <tên>.` |
| Xóa mục vừa xem | Chọn `3` | Xóa `tail`, in `Đã xóa <tên> khỏi lịch sử.` | Lịch sử rỗng: nghiệp vụ báo `ValueError("Lịch sử xem đang trống")`; CLI in `Lỗi: Lịch sử xem đang trống`. |
| Nhập mục cũ | Chọn `4`; nhập tên | Nếu còn chỗ, thêm vào đầu (`head`) và in `Đã nhập <tên> vào đầu lịch sử.` | Tên rỗng hoặc dài hơn 40: `Lỗi: Tên phim phải có từ 1 đến 40 ký tự`. Tên hợp lệ nhưng đã đủ 6 mục: `Lỗi: Lịch sử đã đủ 6 mục, không nhập thêm mục cũ`. Tên được kiểm tra trước giới hạn. |
| Thoát | Chọn `5` | In `Hẹn gặp lại trên Galaxy Play!` và kết thúc | — |
| Chọn chức năng | Số từ `1` đến `5` | Chuyển tới chức năng tương ứng | Không chuyển được chữ thành số: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Số ngoài khoảng: `Lựa chọn không hợp lệ.` |

Hai hàm xóa node của cấu trúc dữ liệu ném `IndexError("danh sách rỗng, không có phần tử để xóa")` nếu rỗng. Hàm nghiệp vụ `undo_last` chuyển tình huống đó thành lỗi nghiệp vụ đã nêu để CLI hiển thị thông báo phù hợp. Mọi lỗi nhập liệu ở CLI đều được báo và vòng lặp tiếp tục.

## 2. Luồng chương trình

1. Tạo lịch sử mẫu gồm bốn mục theo thứ tự cũ nhất đến mới nhất.
2. In menu chính, đọc lựa chọn; dữ liệu không hợp lệ được báo và quay lại menu.
3. Với lựa chọn xem, in theo chiều được chọn và số mục hiện có.
4. Với lựa chọn xem phim, chuẩn hóa/kiểm tra tên, nối vào `tail`; nếu vượt 6, xóa `head`.
5. Với lựa chọn xóa vừa xem, xóa `tail`. Với nhập mục cũ, kiểm tra tên rồi kiểm tra sức chứa và thêm vào `head`.
6. Sau mỗi thao tác, quay lại menu; lựa chọn 5 in lời chào và dừng.

## 3. Sơ đồ prev, next

Mũi tên `next` đi từ trái sang phải; mũi tên `prev` đi từ phải sang trái. `None` đánh dấu đầu/cuối.

### Ba node trước khi xóa

```text
head                                      tail
 |                                          |
 v                                          v
None <-prev- [A] <-prev- [B] <-prev- [C] -next-> None
None <-next- [A] -next-> [B] -next-> [C] -next-> None
```

### `remove_first` với ba node

```text
Trước: head -> [A] <-> [B] <-> [C] <- tail
Sau:   head -------> [B] <-> [C] <- tail
       head.prev = None; [B].prev = None; size: 3 -> 2
```

### `remove_last` với ba node

```text
Trước: head -> [A] <-> [B] <-> [C] <- tail
Sau:   head -> [A] <-> [B] <------- tail
       [B].next = None; tail.next = None; size: 3 -> 2
```

### Xóa node duy nhất

```text
Trước (cả remove_first và remove_last):
head, tail -> [A]   (A.prev = None, A.next = None; size = 1)

Sau:
head = None; tail = None; size = 0
```

Mỗi thao tác xóa chỉ nối lại liên kết của node kế cận và cập nhật `size`; không cần duyệt danh sách.

## 4. Danh sách đơn và danh sách đôi

So sánh danh sách đơn thông thường chỉ giữ `head` với danh sách đôi có cả `head` và `tail`:

| Thao tác | Danh sách đơn | Danh sách đôi | Lý do |
|---|---:|---:|---|
| Thêm ở đầu | O(1) | O(1) | Cập nhật liên kết đầu |
| Thêm ở cuối | O(n) | O(1) | Danh sách đơn phải tìm node cuối; danh sách đôi dùng `tail` |
| Xóa ở đầu | O(1) | O(1) | Dời `head` sang node tiếp theo |
| Xóa ở cuối | O(n) | O(1) | Danh sách đơn phải tìm node đứng trước cuối; danh sách đôi dùng `tail.prev` |
| In mới nhất trước | O(n) thời gian, O(n) bộ nhớ phụ để đảo/đệm | O(n) thời gian, O(1) bộ nhớ phụ | Danh sách đôi duyệt trực tiếp từ `tail` theo `prev` |

Mỗi node danh sách đơn lưu một liên kết `next`. Mỗi node danh sách đôi lưu hai liên kết (`prev`, `next`), tức thêm một liên kết con trỏ mỗi node, bộ nhớ phụ O(1) cho mỗi node.
