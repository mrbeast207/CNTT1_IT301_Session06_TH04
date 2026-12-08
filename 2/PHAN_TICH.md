# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output
- Chức năng 1 (Xem lộ trình): không nhận thêm input; in các điểm nối bằng ` -> ` như `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...`.
- Chức năng 2 (Chèn điểm dừng): nhận `pos` (`int`) và `name` (`str`); hợp lệ thì in `Đã chèn vào vị trí <i> (dịch <k> điểm).`. Bẫy: vị trí không phải số nguyên báo `Lỗi: Vị trí phải là số nguyên`; vị trí ngoài `1..len+1` báo `Lỗi: Vị trí phải từ 1 đến <len + 1>`; tên rỗng hoặc > 40 ký tự báo `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự`.
- Chức năng 3 (Xóa điểm dừng): nhận `pos` (`int`); hợp lệ thì in `Đã xóa <tên> (dịch <k> điểm).`. Bẫy: vị trí sai kiểu báo `Lỗi: Vị trí phải là số nguyên`; list rỗng hoặc vị trí ngoài `1..len` báo `Lỗi: Vị trí phải từ 1 đến <len>`.
- Chức năng 4 (Sắp lại lộ trình): chọn `1` để đảo ngược, in `Đã đảo ngược (<m> lần đổi chỗ).`; chọn `2` và nhập `k` (`int`), in `Đã xoay (<m> lần đổi chỗ).`. Bẫy: menu phụ sai in `Lựa chọn không hợp lệ.`; `k` sai báo lỗi tương ứng.
- Chức năng 5 (Thoát) và menu sai: chọn `5` in `Chúc tài xế giao hàng thuận lợi!` rồi dừng; nhập sai menu in thông báo lỗi và quay lại menu.

## 2. Luồng chương trình
- Khởi tạo `route = make_route()` gồm 5 điểm mẫu.
- Lặp in menu chính, nhận lựa chọn và gọi nhánh xử lý tương ứng.
- Với chèn/xóa/sắp lại, bọc `ValueError` để in `Lỗi: <thông báo>`, giữ nguyên `route` khi có lỗi.
- Khi chèn: thêm phần tử đệm ở cuối rồi dịch ngược từ cuối về vị trí chèn để không ghi đè dữ liệu; khi xóa: dịch xuôi từ vị trí xóa lên rồi `pop()` ô cuối.

## 3. Số điểm phải dịch và Big-O
- Chèn vào list có $n$ điểm:
  - Vị trí 1 (đầu): dịch $n$ điểm, $O(n)$.
  - Ở giữa (vị trí $p$): dịch $n - p + 1$ điểm, $O(n)$.
  - Vị trí $n + 1$ (cuối): dịch $0$ điểm, $O(1)$ khấu hao.
- Xóa khỏi list có $n$ điểm:
  - Vị trí 1 (đầu): dịch $n - 1$ điểm, $O(n)$.
  - Ở giữa (vị trí $p$): dịch $n - p$ điểm, $O(n)$.
  - Vị trí $n$ (cuối): dịch $0$ điểm, $O(1)$.

## 4. Xoay bằng ba lần đảo
- Chạy tay trên 5 điểm mẫu với `k = 3` (bắt đầu từ điểm thứ 3, chỉ số 2):
  - Ban đầu: `["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]`
  - Đảo đoạn đầu (`0..1`): `["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` (1 lần đổi chỗ)
  - Đảo đoạn sau (`2..4`): `["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"]` (1 lần đổi chỗ)
  - Đảo cả list (`0..4`): `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]` (2 lần đổi chỗ)
- Vì sao ba lần đảo đúng: đảo riêng hai đoạn làm đảo trật tự nội bộ từng khối, sau đó đảo toàn bộ list sẽ đảo ngược thứ tự hai khối với nhau mà khôi phục lại thứ tự ban đầu bên trong từng khối.
- Số lần đổi chỗ theo $n$: khoảng $\lfloor(k-1)/2\rfloor + \lfloor(n-k+1)/2\rfloor + \lfloor n/2\rfloor \approx n$ lần, thời gian $O(n)$, chạy nhanh cho 200.000 điểm.
- Bộ nhớ phụ: chỉ dùng vài biến chỉ số/biến tạm $O(1)$, không tạo list mới hay cắt lát như cách làm bằng slice.