'''
Phan tich loi:

Chuong trinh cu duyet theo thang truoc roi moi den chi nhanh.

for month:
    for branch:

Nen ket qua hien thi:
- Thang 1 cua tat ca chi nhanh
- Thang 2 cua tat ca chi nhanh
- Thang 3 cua tat ca chi nhanh

Trong khi yeu cau nghiep vu can:
- Hien thi day du doanh thu cua Chi nhanh 1
- Sau do moi den Chi nhanh 2
- Roi den Chi nhanh 3

Vi vay:
- Vong lap ngoai phai duyet theo chi nhanh
- Vong lap trong duyet theo thang
'''

branch_count = int(input("Nhap so luong chi nhanh: "))
month_count = 3

for branch in range(1, branch_count + 1):

    for month in range(1, month_count + 1):

        revenue = int(
            input(f"Nhap doanh thu Chi nhanh {branch}, thang {month}: ")
        )

        print(
            f"Chi nhanh {branch}, thang {month}: {revenue} trieu dong"
        )