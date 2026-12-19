
import json


# Ý a: Thêm cây giống
def them_cay(ds, ma, ten, so_luong):
    if not isinstance(ma, str) or not isinstance(ten, str):
        return False

    ma = ma.strip()
    ten = ten.strip()

    if ma == "" or ten == "":
        return False

    if type(so_luong) is not int or so_luong < 0:
        return False

    for cay in ds:
        if cay["ma"] == ma:
            return False

    ds.append({
        "ma": ma,
        "ten": ten,
        "so_luong": so_luong
    })

    return True


# Ý b: Tìm kiếm và cập nhật
def tim_cay(ds, ma):
    for cay in ds:
        if cay["ma"] == ma:
            return cay

    return None


def cap_nhat_cay(ds, ma, so_luong):
    if type(so_luong) is not int or so_luong < 0:
        return False

    cay = tim_cay(ds, ma)

    if cay is None:
        return False

    cay["so_luong"] = so_luong

    return True


# Ý c: Xóa và tính tổng
def xoa_cay(ds, ma):
    cay = tim_cay(ds, ma)

    if cay is None:
        return False

    ds.remove(cay)

    return True


def tong_so_luong(ds):
    tong = 0

    for cay in ds:
        tong += cay["so_luong"]

    return tong


# Ý d: Lưu và đọc JSON
def luu_json(ds, duong_dan):
    with open(duong_dan, "w", encoding="utf-8") as f:
        json.dump(ds, f, ensure_ascii=False, indent=4)


def doc_json(duong_dan):
    try:
        with open(duong_dan, "r", encoding="utf-8") as f:
            return json.load(f)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        raise ValueError("JSON sai định dạng")


# Hàm hiển thị danh sách
def hien_thi(ds):
    if not ds:
        print("Danh sách đang trống")
        return

    for cay in ds:
        print(
            cay["ma"],
            cay["ten"],
            cay["so_luong"],
            sep=" - "
        )


# Ý e, f: Menu và xử lý lỗi
def main():
    try:
        ds = doc_json("caygiong.json")
    except ValueError as e:
        print(e)
        return

    while True:
        print("\n===== QUẢN LÝ CÂY GIỐNG =====")
        print("1. Thêm cây giống")
        print("2. Hiển thị danh sách")
        print("3. Tìm kiếm cây giống")
        print("4. Cập nhật số lượng")
        print("5. Xóa cây giống")
        print("6. Tính tổng số lượng")
        print("0. Lưu dữ liệu và thoát")

        chon = input("Nhập lựa chọn: ").strip()

        try:
            if chon == "1":
                ma = input("Nhập mã cây: ")
                ten = input("Nhập tên cây: ")
                sl = int(input("Nhập số lượng: "))

                if them_cay(ds, ma, ten, sl):
                    print("Thêm thành công")
                else:
                    print("Thêm thất bại")

            elif chon == "2":
                hien_thi(ds)

            elif chon == "3":
                ma = input("Nhập mã cây: ").strip()
                cay = tim_cay(ds, ma)

                if cay is not None:
                    hien_thi([cay])
                else:
                    print("Không tìm thấy cây giống")

            elif chon == "4":
                ma = input("Nhập mã cây: ").strip()
                sl = int(input("Nhập số lượng mới: "))

                if cap_nhat_cay(ds, ma, sl):
                    print("Cập nhật thành công")
                else:
                    print("Không tìm thấy cây hoặc số lượng không hợp lệ")

            elif chon == "5":
                ma = input("Nhập mã cây: ").strip()

                if xoa_cay(ds, ma):
                    print("Xóa thành công")
                else:
                    print("Không tìm thấy cây giống")

            elif chon == "6":
                print("Tổng số lượng:", tong_so_luong(ds))

            elif chon == "0":
                luu_json(ds, "caygiong.json")
                print("Đã lưu dữ liệu")
                break

            else:
                print("Lựa chọn không hợp lệ")

        except ValueError:
            print("Số lượng phải là số nguyên")

        except OSError:
            print("Không thể lưu dữ liệu")


if __name__ == "__main__":
    main()
