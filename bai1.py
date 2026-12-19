
class VeThamQuan:
    def __init__(self, ma, ten, gia_ve):
        if not isinstance(ma, str) or not ma.strip():
            raise ValueError("Mã vé không hợp lệ")

        if not isinstance(ten, str) or not ten.strip():
            raise ValueError("Tên vé không hợp lệ")

        if type(gia_ve) not in (int, float) or not gia_ve >= 0:
            raise ValueError("Giá vé không hợp lệ")

        self.ma = ma.strip()
        self.ten = ten.strip()
        self.gia_ve = gia_ve

    def tinh_tien(self):
        return self.gia_ve

    def __str__(self):
        return f"{self.ma} - {self.ten}"


class VeDichVu(VeThamQuan):
    def __init__(self, ma, ten, gia_ve, so_luot, phi_dich_vu):
        super().__init__(ma, ten, gia_ve)

        if type(so_luot) is not int or so_luot < 0:
            raise ValueError("Số lượt không hợp lệ")

        if type(phi_dich_vu) not in (int, float) or not phi_dich_vu >= 0:
            raise ValueError("Phí dịch vụ không hợp lệ")

        self.so_luot = so_luot
        self.phi_dich_vu = phi_dich_vu

    def tinh_tien(self):
        return self.gia_ve + self.so_luot * self.phi_dich_vu


if __name__ == "__main__":
    v1 = VeThamQuan("V01", "Vé tham quan", 100000)

    v2 = VeDichVu("V02", "Vé trải nghiệm", 150000, 3, 50000)

    print(f"{v1}: {v1.tinh_tien()} đồng")
    print(f"{v2}: {v2.tinh_tien()} đồng")
