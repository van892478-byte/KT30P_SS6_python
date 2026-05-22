# bài 1:
so_luong = int(input("nhập số lượng tồn kho của mặt hàng đó ") )


if so_luong >= 50 :
    print(" tình trạng hàng đầy kho ")
elif 10 <= so_luong < 50 :
    print("Tình trạng : mức an toàn")
else :
    print(" Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")
    
# Bài 2:
tong_hang_loi = 0

while True:

    so_loi = int(input("Nhập số lượng hàng lỗi (-1 để kết thúc): "))

    if so_loi == -1:
        break

    tong_hang_loi = tong_hang_loi + so_loi

print("Tổng số hàng lỗi thu hồi trong ngày là:", tong_hang_loi)


# bài 3:
ton_kho = 100

while True:
    
    so_luong_xuat = int(input("Nhập số lượng muốn xuất: "))

    if so_luong_xuat < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")

    elif so_luong_xuat > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại!")

    else:
        ton_kho = ton_kho - so_luong_xuat

        print("=> Xuất kho thành công!")
        print("Tồn kho còn lại:", ton_kho)

        break