# ĐỀ MẪU ÔN TẬP KỸ THUẬT LẬP TRÌNH

- **Môn:** Kỹ thuật lập trình (Python)
- **Thời gian:** 120 phút
- **Thang điểm:** 10 điểm

**Yêu cầu chung:** Sinh viên tạo thư mục `MSSV_HoTen`, lưu mỗi câu thành một tệp Python riêng theo tên quy định. Sử dụng đúng tên lớp, tên hàm và giá trị trả về theo đề bài.

## Câu 1. Lập trình hướng đối tượng (4,0 điểm)

Lưu chương trình vào tệp `bai1.py`.

Một khu du lịch cần xây dựng chương trình tính tiền vé tham quan và vé có sử dụng dịch vụ bổ sung.

### a) Xây dựng lớp VeThamQuan (1,0 điểm)

Lớp gồm ba thuộc tính:

- `ma`: Mã vé.
- `ten`: Tên vé.
- `gia_ve`: Giá vé cơ bản.

Xây dựng phương thức khởi tạo `__init__()` nhận đầy đủ ba thuộc tính và phương thức `tinh_tien()` trả về giá vé cơ bản.

### b) Kiểm tra dữ liệu và hiển thị thông tin (1,0 điểm)

- Mã và tên không được để trống sau khi loại bỏ khoảng trắng ở đầu và cuối.
- Giá vé phải là số lớn hơn hoặc bằng 0.
- Nếu dữ liệu không hợp lệ, phát sinh ngoại lệ `ValueError`.
- Xây dựng phương thức `__str__()` trả về thông tin theo định dạng "ma - ten".

### c) Xây dựng lớp VeDichVu kế thừa lớp VeThamQuan (1,5 điểm)

Bổ sung hai thuộc tính:

- `so_luot`: Số lượt sử dụng dịch vụ, là số nguyên không âm.
- `phi_dich_vu`: Phí mỗi lượt dịch vụ, là số không âm.

Sử dụng `super().__init__()` để khởi tạo thuộc tính của lớp cha. Nếu dữ liệu bổ sung không hợp lệ, phát sinh ngoại lệ `ValueError`.

Ghi đè phương thức `tinh_tien()` để tính và trả về tổng tiền theo công thức:

**Tổng tiền = Giá vé + Số lượt × Phí dịch vụ.**

### d) Khởi tạo đối tượng và hiển thị kết quả (0,5 điểm)

Cho bảng dữ liệu:

| Mã vé | Tên vé | Giá vé (đồng) | Số lượt | Phí dịch vụ (đồng) |
|---|---|---:|---:|---:|
| V01 | Vé tham quan | 100.000 | – | – |
| V02 | Vé trải nghiệm | 150.000 | 3 | 50.000 |

Khởi tạo hai đối tượng tương ứng và hiển thị thông tin, tổng tiền của từng đối tượng.

Kết quả mong đợi:

```text
V01 - Vé tham quan: 100000 đồng
V02 - Vé trải nghiệm: 300000 đồng
```

## Câu 2. Xây dựng chương trình quản lý cây giống (6,0 điểm)

Lưu chương trình vào tệp `bai2.py`.

Một vườn ươm cần xây dựng chương trình quản lý cây giống gồm mã cây, tên cây và số lượng.

| Mã cây | Tên cây giống | Số lượng |
|---|---|---:|
| C01 | Cây xoài | 120 |
| C02 | Cây ổi | 80 |
| C03 | Cây mít | 50 |

Danh sách cây giống được lưu dưới dạng danh sách các từ điển, ví dụ:

```python
ds = [
    {"ma": "C01", "ten": "Cây xoài", "so_luong": 120},
    {"ma": "C02", "ten": "Cây ổi", "so_luong": 80},
    {"ma": "C03", "ten": "Cây mít", "so_luong": 50}
]
```

### a) Thêm cây giống (1,0 điểm)

Viết hàm `them_cay(ds, ma, ten, so_luong)` để thêm cây giống vào danh sách.

- Mã và tên không được rỗng.
- Mã không được trùng.
- Số lượng là số nguyên không âm.
- Thành công trả về `True`, thất bại trả về `False`.

### b) Tìm kiếm và cập nhật (1,0 điểm)

- `tim_cay(ds, ma)`: Tìm cây theo mã, trả về từ điển thông tin nếu tìm thấy, ngược lại trả về `None`.
- `cap_nhat_cay(ds, ma, so_luong)`: Cập nhật số lượng theo mã. Số lượng mới phải là số nguyên không âm. Thành công trả về `True`, thất bại trả về `False`.

### c) Xóa và tính tổng số lượng (1,0 điểm)

- `xoa_cay(ds, ma)`: Xóa cây giống theo mã. Thành công trả về `True`, thất bại trả về `False`.
- `tong_so_luong(ds)`: Tính và trả về tổng số lượng cây giống. Với dữ liệu mẫu, tổng số lượng là 250.

Các thao tác thất bại không được làm thay đổi danh sách.

### d) Đọc và lưu dữ liệu JSON (1,0 điểm)

- `luu_json(ds, duong_dan)`: Lưu danh sách cây giống vào tệp JSON sử dụng UTF-8.
- `doc_json(duong_dan)`: Đọc và trả về danh sách cây giống. Nếu tệp chưa tồn tại, trả về danh sách rỗng `[]`; nếu JSON sai định dạng, phát sinh ngoại lệ `ValueError`.

### e) Xây dựng menu chương trình (1,5 điểm)

Chương trình đọc dữ liệu từ tệp `caygiong.json` khi khởi động và hiển thị menu:

```text
====== QUẢN LÝ CÂY GIỐNG ======
1. Thêm cây giống
2. Hiển thị danh sách
3. Tìm kiếm cây giống
4. Cập nhật số lượng
5. Xóa cây giống
6. Tính tổng số lượng
0. Lưu dữ liệu và thoát
```

Thực hiện đúng chức năng theo lựa chọn của người dùng. Khi chọn 0, lưu danh sách vào tệp `caygiong.json` và kết thúc chương trình.

### f) Xử lý lỗi nhập liệu (0,5 điểm)

Thông báo khi nhập lựa chọn không hợp lệ, nhập sai số lượng hoặc không tìm thấy cây giống. Cho phép người dùng tiếp tục thao tác, không làm chương trình kết thúc đột ngột.

## Yêu cầu nộp bài

Nộp thư mục `MSSV_HoTen` gồm ba tệp:

- `bai1.py`
- `bai2.py`
- `caygiong.json`

Sử dụng dữ liệu mẫu để kiểm tra chương trình.

**HẾT**
