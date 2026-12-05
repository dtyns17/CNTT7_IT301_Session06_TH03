# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Bẫy / lỗi |
|---|---|---|---|
| Xem danh sách | 1 | Mỗi đơn gồm STT, mã, trạng thái, tiền; Tổng: n đơn | Chưa có đơn nào. nếu rỗng |
| Nhận đơn | 2, mã và số tiền (chuỗi) | Đã nhận đơn, mã và tiền | Mã đơn phải có dạng PC và 4 chữ số; Số tiền phải là số nguyên dương |
| Hủy đơn | 3, mã (chuỗi) | Đã hủy k đơn. | Không có đơn MÃ đang chờ |
| Bỏ đơn hủy | 4, 1 | Đã bỏ k đơn hủy. Còn n đơn. | Rỗng hoặc không có đơn hủy: k = 0 |
| Gộp đơn trùng | 4, 2 | Đã gộp k đơn trùng. Còn n đơn. | A, B, A không gộp; rỗng hoặc một đơn: k = 0 |
| Đảo thứ tự | 4, 3 | Đã đảo thứ tự danh sách. | Rỗng hoặc một đơn giữ nguyên |
| Thoát | 5 | Đã chốt danh sách đơn. Tạm biệt! | Không áp dụng |
| Menu phụ sai | Ngoài 1–3 | Quay về menu chính | Lựa chọn không hợp lệ. |
| Menu chính sai | Ngoài 1–5 | In lại menu chính | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Mã được bỏ khoảng trắng ở hai đầu và chuyển thành chữ hoa. Lỗi nghiệp vụ có tiền tố `Lỗi: `; dữ liệu không bị thay đổi khi nhập sai. Hủy đơn đổi tất cả đơn MOI cùng mã thành HUY. Nhận đơn trùng vẫn được phép.

## 2. Luồng chương trình

1. Khởi tạo danh sách mẫu bằng make_orders, hiển thị menu và đọc lựa chọn.
2. Xem đơn: duyệt và định dạng số tiền bằng money.
3. Nhận đơn: kiểm tra mã, số tiền rồi thêm vào cuối.
4. Hủy: duyệt toàn bộ, đổi trạng thái các đơn MOI cùng mã, đếm số đơn đã hủy; nếu không có thì báo lỗi.
5. Dọn: đọc lựa chọn phụ. Bỏ đơn hủy bằng compact rồi cắt đuôi; gộp bằng cách ghi đơn đầu của mỗi nhóm liên tiếp vào vùng đầu; đảo bằng hai chỉ số tiến từ hai đầu.
6. Bắt ValueError, in thông báo và tiếp tục menu. Lựa chọn 5 kết thúc.

## 3. Chạy tay compact

Dùng chỉ số từ 0. Mỗi mã bên dưới được rút gọn bằng cách bỏ tiền tố PC. Hai mã 1002 và 1004 là HUY, các mã khác là MOI. Chỉ số ghi là vị trí tiếp theo dành cho đơn MOI. Khi đọc được MOI ở vị trí khác chỉ số ghi, hoán đổi hai phần tử và đếm 2 lần gán vào list. Nếu đọc được HUY, không tăng chỉ số ghi.

| Đọc | Ghi trước | Ghi sau | Danh sách mã sau bước | Gán tích lũy |
|---:|---:|---:|---|---:|
| 0 | 0 | 1 | 1001 1002 1003 1003 1004 1005 1005 1005 1006 | 0 |
| 1 | 1 | 1 | 1001 1002 1003 1003 1004 1005 1005 1005 1006 | 0 |
| 2 | 1 | 2 | 1001 1003 1002 1003 1004 1005 1005 1005 1006 | 2 |
| 3 | 2 | 3 | 1001 1003 1003 1002 1004 1005 1005 1005 1006 | 4 |
| 4 | 3 | 3 | 1001 1003 1003 1002 1004 1005 1005 1005 1006 | 4 |
| 5 | 3 | 4 | 1001 1003 1003 1005 1004 1002 1005 1005 1006 | 6 |
| 6 | 4 | 5 | 1001 1003 1003 1005 1005 1002 1004 1005 1006 | 8 |
| 7 | 5 | 6 | 1001 1003 1003 1005 1005 1005 1004 1002 1006 | 10 |
| 8 | 6 | 7 | 1001 1003 1003 1005 1005 1005 1006 1002 1004 | 12 |

Kết quả compact trả (7, 12), giữ nguyên 9 đơn. Bảy đơn MOI đầu tiên giữ đúng thứ tự; hai đơn HUY nằm cuối. Bất biến: trước mỗi bước, vùng trước chỉ số ghi chứa đúng các đơn MOI đã đọc theo thứ tự; vùng từ ghi đến đọc chứa các đơn HUY đã đọc. Hoán đổi không làm mất phần tử chưa đọc. drop_cancelled cắt đuôi từ chỉ số 7, còn 7 đơn.

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch hoặc gán | Big-O thời gian |
|---|---|---|
| remove trong vòng lặp | Xóa ở đầu n lần có thể dịch n(n-1)/2 phần tử; remove còn phải tìm phần tử | O(n²) |
| Dồn tại chỗ | Không dịch cả đoạn sau mỗi lần; tối đa 2n lần gán khi compact | O(n) |

Với 200.000 đơn xen kẽ MOI, HUY, xóa từng đơn HUY theo thứ tự gây 99.999 + 99.998 + ... + 0 lần dịch đơn MOI và cùng số lần dịch đơn HUY, tổng 9.999.900.000 lượt dịch. Compact chỉ duyệt 200.000 phần tử, hoán đổi 99.999 lần (199.998 lần gán). `del orders[k:]` thực hiện một lần, chỉ bỏ phần đuôi, không dịch các phần tử giữ lại; chi phí tối đa O(n), nên tổng vẫn O(n). Không tạo danh sách kết quả mới; thuật toán dùng O(1) biến phụ (không tính chi phí nội bộ của Python khi xóa lát cắt).

| Thao tác | Thời gian | Lý do |
|---|---|---|
| add_order | O(1) khấu hao | Thêm cuối list, xét mã và tiền có độ dài giới hạn |
| cancel_order | O(n) | Duyệt toàn bộ để hủy mọi đơn cùng mã |
| compact | O(n) | Một lượt đọc, mỗi lần tối đa hai phép gán |
| drop_cancelled | O(n) | Dồn và cắt đuôi một lần |
| merge_duplicates | O(n) | So sánh với đơn cuối vùng giữ lại, ghi rồi cắt đuôi |
| reverse_in_place | O(n) | Hoán đổi tối đa floor(n/2) cặp |

Đảo và gộp trên danh sách rỗng hoặc một đơn không lỗi. Gộp chỉ giữ đơn đầu mỗi nhóm mã liên tiếp, bất kể trạng thái hay số tiền. Danh sách lớn không dùng remove, pop, insert trong các hàm dọn.
