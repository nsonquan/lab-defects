# BÁO CÁO THỰC HÀNH: TÌM LỖI, SỬA LỖI VÀ TÁI CẤU TRÚC MÃ

## 1. Thông tin nhóm
* Tên nhóm: 8
* **Thành viên & Vai trò:
  * [Nguyễn Sơn Quân] — Người kiểm thử / Người lập trình
  * [Nguyễn Mạnh Trung] — Người rà soát
  * [Lê MInh Quân] — Người ghi chép

---

## 2. Nhật ký lỗi (Defect Log)

| Mã lỗi | Hàm / Dòng | Quy tắc vi phạm | Triệu chứng & Nguyên nhân gốc | Mức độ | Trạng thái | Commit sửa |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **D1** | `calc_total` | R4 | Đơn đúng bằng 500 vẫn bị tính phí ship 30 do dùng `>` thay vì `>=`. | Cao | Đã sửa | `357236d` |
| **D2** | `cancel_order` | R6 | Đơn trạng thái `shipped`/`cancelled` vẫn hủy được do kiểm tra `!= "delivered"`. | Cao | Đã sửa | `00ebd7d` |
| **D3** | `paginate` | R8 | Trang 1 bị cắt sai từ phần tử thứ `size` do tính `page * size` thay vì `(page - 1) * size`. | Trung bình | Đã sửa | `2f26694` |
| **D4** | `calc_total` | R2 | Mã `FIXED50` làm tổng tiền âm khi tổng phụ < 50 do thiếu chặn dưới `max(0, ...)`. | Cao | Đã sửa | `164578d` |
| **D5** | `calc_total` | R2 | Mã giảm giá không hợp lệ gây lỗi `KeyError` do truy cập thẳng `RATES[o.coupon]`. | Cao | Đã sửa | `d26f0ce` |
| **D6** | `calc_total` | R5 | Tổng thanh toán chưa làm tròn 2 chữ số thập phân ở bước cuối (`round(..., 2)`). | Trung bình | Đã sửa | `4e2b6c0` |
| **D7** | `find_orders_by_customer` | R7 | Tìm tên khách trả về cả chuỗi con (vd `"An"` khớp `"Anh"`) do dùng toán tử `in`. | Trung bình | Đã sửa | `b6cf9be` |
| **D8** | `average_order_value` | R9 | Truyền danh sách đơn rỗng `[]` gây `ZeroDivisionError` thay vì trả về `0`. | Cao | Đã sửa | `c1ebf64` |
| **D9** | `Order.__init__` | R11 | Dùng tham số mặc định `items=[]` khiến các đơn tạo mới dùng chung danh sách; sửa thành `items=None` và khởi tạo list mới. | Cao | Đã sửa | `e6bb21e`, `cc6e3a8` |
| **D10** | `load_orders` | R12 | Mở tệp bằng `open()` trực tiếp không đóng tệp sau khi đọc JSON; đổi sang `with open(...)`. | Thấp | Đã sửa | `71ff2f8` |

---

## 3. Nhật ký tái cấu trúc (Refactoring Log)

| Bước | Phép tái cấu trúc | Vị trí áp dụng | Lý do & Lợi ích | Commit |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Characterization test | `test_found_defects.py` | Khóa hành vi định dạng hóa đơn của `invoice_text` trước khi sửa mã. | `ba3eeed` |
| 2 | Xóa import thừa và mã chết | Đầu tệp & `calc_total` | Loại bỏ `os`, `datetime` và biến chú thích thừa gây nhiễu. | `318cb0b` |
| 3 | Thay số ma thuật bằng hằng số | Đầu tệp & `calc_total` | Đặt hằng số `TAX_RATE`, `SHIPPING_FEE`, `FREE_SHIPPING_MIN`, `FIXED_COUPON_AMOUNT` giúp dễ đọc, dễ bảo trì. | `fb8fdb2` |
| 4 | Đổi tên biến một chữ cái | Toàn bộ hàm trong `orders.py` | Đổi `o, t, i, s, x, lst, r` thành tên có nghĩa rõ ràng. | `915d1a5`, `800a202` |
| 5 | Dùng `sum()` và list comprehension | `calc_total`, `find_orders_by_customer`, `load_orders` | Mã ngắn gọn, đúng chuẩn Python (Pythonic), giảm vòng lặp lồng nhau. | `7fa0542` |
| 6 | Sử dụng f-string | `invoice_text` | Thay thế phép cộng chuỗi `+ str(...)` giúp định dạng văn bản trực quan hơn. | `571f84a` |

---

## 4. Bảng đo lường chỉ số Trước / Sau tái cấu trúc

| Chỉ số đo lường | Trước tái cấu trúc | Sau tái cấu trúc | Ghi chú |
| :--- | :---: | :---: | :--- |
| Tổng số dòng mã (`orders.py`) | 109 | 89 | Gọn hơn 20 dòng sau khi áp dụng comprehension và f-string |
| Số import / mã chết thừa | 3 | 0 | Đã xóa `import os`, `import datetime` và `# old_total` |
| Số biến tên 1 chữ cái | 7 | 0 | Đã đổi toàn bộ sang tên đầy đủ ý nghĩa |
| Số số ma thuật (magic numbers) | 5 | 0 | Đã gom thành hằng số viết hoa ở đầu tệp |
| Kết quả chạy `pytest` | 20 passed | 20 passed | Hành vi nghiệp vụ bảo toàn 100% |

---

## 5. Câu hỏi làm rõ đặc tả (Ambiguities)
1. **Quy tắc R1 / R2:** Đặc tả không nêu rõ hệ thống cần xử lý thế nào nếu mặt hàng được thêm vào có đơn giá âm (`price < 0`) hoặc số lượng không dương (`qty <= 0`). Nhóm giữ nguyên hành vi hiện tại và đề xuất bổ sung kiểm tra `ValueError`.
2. **Quy tắc R13:** Đặc tả không quy định định dạng số thập phân trên chuỗi hóa đơn `invoice_text` khi tổng tiền là số chẵn (ví dụ hiển thị `228.0` hay `228.00`). Nhóm giữ nguyên hành vi `str(calc_total(order))` thông qua characterization test.

---

## 6. Phản tư (Reflection)
1. **Bài học lớn nhất từ quy trình TDD thu nhỏ:** Việc viết test thất bại trước khi sửa giúp xác nhận chính xác lỗi có tồn tại và đảm bảo sau khi sửa không làm hỏng các tính năng khác.
2. **Giá trị của việc chia nhỏ commit:** Mỗi lỗi và mỗi phép tái cấu trúc nằm trên một commit độc lập giúp dễ dàng truy vết lịch sử, kiểm tra thay đổi và hoàn tác (revert) an toàn nếu phát sinh sự cố.
3. **Kinh nghiệm phân tích giá trị biên:** Nhiều lỗi nghiêm trọng không nằm ở luồng chính mà ẩn ở các điểm biên như đơn hàng đúng bằng 500, danh sách rỗng `[]`, hoặc mã giảm giá làm âm tổng tiền.
4. **Vai trò của Characterization Test:** Giúp tự tin dọn dẹp và viết lại hàm `invoice_text` mà không lo làm sai lệch định dạng chuỗi đầu ra vốn chưa được đặc tả chi tiết.
5. **Bài học về quản lý trạng thái mặc định trong Python:** Sử dụng tham số mặc định có thể biến đổi như `items=[]` dễ gây lỗi rò rỉ dữ liệu giữa các đối tượng; luôn phải dùng `None` và khởi tạo mới bên trong hàm.
