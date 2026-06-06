import functools

danh_sach_san_pham = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def hien_thi_tem_nhan():
    """
    Hiển thị tem nhãn sản phẩm.
    """

    print("\n--- DANH SÁCH TEM NHÃN ---")

    mau = "Mã: {ma:<10} | Tên: {ten:<22} | Giá: {gia} VND | Rating: {danh_gia}*"

    for san_pham in danh_sach_san_pham:
        try:
            tach = san_pham.split('-')

            ma = tach[0]
            ten = tach[1]
            gia = int(tach[2])
            danh_gia = tach[3]

            du_lieu = {
                "ma": ma,
                "ten": ten,
                "gia": f"{gia:,}",
                "danh_gia": danh_gia
            }

            print(mau.format_map(du_lieu))

        except IndexError:
            print(f"Bỏ qua sản phẩm {tach[0]} do sai cấu trúc dữ liệu")

        except ValueError:
            print(f"Sản phẩm {tach[0]} có dữ liệu giá không hợp lệ")


def sap_xep_san_pham():
    """
    Sắp xếp theo rating giảm dần và giá tăng dần.
    """

    def khoa_sap_xep(san_pham):
        try:
            tach = san_pham.split('-')

            gia = tach[2]
            danh_gia = tach[3]

            if not gia.isdigit():
                return (999999, 999999)

            return (-float(danh_gia), int(gia))

        except:
            return (999999, 999999)

    danh_sach_san_pham.sort(key=lambda sp: khoa_sap_xep(sp))

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for i in range(len(danh_sach_san_pham)):
        print(f"{i + 1}. {danh_sach_san_pham[i]}")


def tinh_tong_gia_tri():
    """
    Tính tổng giá trị kho bằng reduce.
    """

    danh_sach_gia = []

    for san_pham in danh_sach_san_pham:
        try:
            tach = san_pham.split('-')

            gia = tach[2]

            if gia.isdigit():
                danh_sach_gia.append(int(gia))

        except:
            continue

    tong = functools.reduce(lambda a, b: a + b, danh_sach_gia)

    return tong


while True:
    try:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm")
        print("2. Sắp xếp sản phẩm thông minh")
        print("3. Tính tổng giá trị kho hàng")
        print("4. Đóng hệ thống")
        print("================================================")

        lua_chon = input("Chọn chức năng (1-4): ")

        if lua_chon == "1":
            hien_thi_tem_nhan()

        elif lua_chon == "2":
            sap_xep_san_pham()

        elif lua_chon == "3":
            tong = tinh_tong_gia_tri()

            print("\n--- TỔNG GIÁ TRỊ KHO ---")
            print(f"Tổng giá trị các mặt hàng hiện tại là: {tong:,} VND.")

        elif lua_chon == "4":
            print("Đóng hệ thống thành công.")
            break

        else:
            print("Vui lòng nhập từ 1 đến 4.")

    except Exception as loi:
        print("Lỗi:", loi)