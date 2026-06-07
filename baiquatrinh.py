import json

# ========================= HÀM XẾP LOẠI =========================
def xep_loai(diem_tb):
    if diem_tb < 5:
        return "Yếu"
    elif diem_tb < 7:
        return "Trung Bình"
    elif diem_tb < 8:
        return "Khá"
    else:
        return "Giỏi"


# ========================= DỮ LIỆU =========================
students = []


# ========================= ĐỌC FILE =========================
def load_data():
    global students

    try:
        with open("data.json", "r", encoding="utf-8") as f:
            students = json.load(f)
    except:
        students = []
        print("Không tìm thấy file data.json")


# ========================= LƯU FILE =========================
def save_data():
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=4)


# ========================= HIỂN THỊ =========================
def hien_thi():
    if len(students) == 0:
        print("Danh sách trống")
        return

    print("-" * 90)
    print(f"{'Mã SV':<10}{'Tên':<25}{'Toán':<10}{'Lý':<10}{'Hóa':<10}{'TB':<10}{'Xếp loại'}")
    print("-" * 90)

    for sv in students:
        print(f"{sv['ma_sv']:<10}{sv['ten']:<25}{sv['toan']:<10}"
              f"{sv['ly']:<10}{sv['hoa']:<10}"
              f"{sv['diem_tb']:<10.2f}{sv['xep_loai']}")

    print("-" * 90)


# ========================= THÊM SINH VIÊN =========================
def them_sv():
    ma_sv = input("Nhập mã SV: ")

    for sv in students:
        if sv["ma_sv"] == ma_sv:
            print("Mã sinh viên đã tồn tại")
            return

    ten = input("Nhập tên: ")

    toan = float(input("Nhập điểm Toán: "))
    ly = float(input("Nhập điểm Lý: "))
    hoa = float(input("Nhập điểm Hóa: "))

    if not (0 <= toan <= 10 and 0 <= ly <= 10 and 0 <= hoa <= 10):
        print("Điểm phải từ 0 -> 10")
        return

    diem_tb = (toan + ly + hoa) / 3
    loai = xep_loai(diem_tb)

    sv = {
        "ma_sv": ma_sv,
        "ten": ten,
        "toan": toan,
        "ly": ly,
        "hoa": hoa,
        "diem_tb": diem_tb,
        "xep_loai": loai
    }

    students.append(sv)
    save_data()

    print("Thêm sinh viên thành công")


# ========================= CẬP NHẬT =========================
def cap_nhat():
    ma_sv = input("Nhập mã SV cần sửa: ")

    for sv in students:
        if sv["ma_sv"] == ma_sv:

            sv["toan"] = float(input("Nhập điểm Toán mới: "))
            sv["ly"] = float(input("Nhập điểm Lý mới: "))
            sv["hoa"] = float(input("Nhập điểm Hóa mới: "))

            sv["diem_tb"] = (sv["toan"] + sv["ly"] + sv["hoa"]) / 3
            sv["xep_loai"] = xep_loai(sv["diem_tb"])

            save_data()

            print("Cập nhật thành công")
            return

    print("Không tìm thấy sinh viên")


# ========================= XOÁ =========================
def xoa_sv():
    ma_sv = input("Nhập mã SV cần xoá: ")

    for sv in students:
        if sv["ma_sv"] == ma_sv:

            confirm = input("Bạn có chắc muốn xoá? (y/n): ")

            if confirm.lower() == "y":
                students.remove(sv)
                save_data()
                print("Đã xoá sinh viên")

            return

    print("Không tìm thấy sinh viên")


# ========================= TÌM KIẾM =========================
def tim_kiem():
    keyword = input("Nhập tên hoặc mã SV: ").lower()

    found = False

    for sv in students:
        if keyword in sv["ten"].lower() or keyword == sv["ma_sv"].lower():

            print("-" * 60)
            print("Mã SV:", sv["ma_sv"])
            print("Tên:", sv["ten"])
            print("Điểm TB:", round(sv["diem_tb"], 2))
            print("Xếp loại:", sv["xep_loai"])

            found = True

    if not found:
        print("Không tìm thấy")


# ========================= SẮP XẾP =========================
def sap_xep():
    print("1. Điểm TB giảm dần")
    print("2. Tên tăng dần")

    choose = input("Chọn kiểu sắp xếp: ")

    if choose == "1":
        students.sort(key=lambda x: x["diem_tb"], reverse=True)

    elif choose == "2":
        students.sort(key=lambda x: x["ten"])

    save_data()

    print("Sắp xếp thành công")


# ========================= THỐNG KÊ =========================
def thong_ke():
    gioi = 0
    kha = 0
    tb = 0
    yeu = 0

    for sv in students:
        match sv["xep_loai"]:
            case "Giỏi":
                gioi += 1

            case "Khá":
                kha += 1

            case "Trung Bình":
                tb += 1

            case "Yếu":
                yeu += 1

    print("Giỏi:", gioi)
    print("Khá:", kha)
    print("Trung Bình:", tb)
    print("Yếu:", yeu)


# ========================= MAX / MIN =========================
def max_min():
    if len(students) == 0:
        print("Danh sách trống")
        return

    max_sv = max(students, key=lambda x: x["diem_tb"])
    min_sv = min(students, key=lambda x: x["diem_tb"])

    print("\nSinh viên điểm cao nhất")
    print(max_sv["ten"], "-", round(max_sv["diem_tb"], 2))

    print("\nSinh viên điểm thấp nhất")
    print(min_sv["ten"], "-", round(min_sv["diem_tb"], 2))


# ========================= PHÂN LOẠI =========================
def phan_loai():
    for sv in students:
        print(f"{sv['ten']} --> {sv['xep_loai']}")


# ========================= MENU =========================
load_data()

while True:
    print("\n========== MENU ==========")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm mới sinh viên")
    print("3. Cập nhật thông tin sinh viên")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Sắp xếp danh sách sinh viên")
    print("7. Thống kê điểm TB")
    print("8. Liệt kê sinh viên điểm cao nhất / thấp nhất")
    print("9. Phân loại học lực")
    print("10. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:

        case "1":
            hien_thi()

        case "2":
            them_sv()

        case "3":
            cap_nhat()

        case "4":
            xoa_sv()

        case "5":
            tim_kiem()

        case "6":
            sap_xep()

        case "7":
            thong_ke()

        case "8":
            max_min()

        case "9":
            phan_loai()

        case "10":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")
