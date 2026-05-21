# Nhập số lượng chi nhánh
branch_count = int(input("Nhap so luong chi nhanh: "))
month_count = 3

# Danh sách lưu doanh thu
revenues = []

# Nhập dữ liệu
for branch in range(1, branch_count + 1):
    branch_data = []

    for month in range(1, month_count + 1):
        revenue = int(
            input(f"Nhap doanh thu Chi nhanh {branch}, thang {month}: ")
        )

        branch_data.append(revenue)

    revenues.append(branch_data)

# In báo cáo
print("\n----- BAO CAO DOANH THU -----")

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print(
            f"Chi nhanh {branch}, thang {month}: "
            f"{revenues[branch-1][month-1]} trieu dong"
        )