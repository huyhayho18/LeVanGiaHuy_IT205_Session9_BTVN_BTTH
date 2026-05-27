branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    choice = int(input("""===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): """))
    
    match choice:
        case 1:
            print("""--  BÁO CÁO DOANH THU TỔNG HỢP ---
Tên cơ sở | Doanh Thu   | Trạng thái
------------------------------------""")
            for index in range(len(branch_names)):
                if target_achieved[index] == True:
                    status = "Đạt"
                else:
                    status = "Không đạt"
                print(f"{branch_names[index]} | {daily_revenues[index]} | {status}")
            print("----------------------------------------------------")
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues)} VND")
        case 2:
            index_max = daily_revenues.index(max(daily_revenues))
            index_min = daily_revenues.index(min(daily_revenues))
            print(f"""--- THỐNG KÊ CƠ SỞ NỔI BẬT ---
- Cơ sở co doanh thu CAO NHAT: {branch_names[index_max]} ({daily_revenues[index_max] }VND)
- Co so co doanh thu THAP NHAT: {branch_names[index_min]} ({daily_revenues[index_min] }VND)""")
        case 3:
            failed_branches = []
            for index in range(len(target_achieved)):
                if target_achieved[index] == False:
                    failed_branches.append(branch_names[index])
            print("--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
            print(f"[{failed_branches}]")
        case 4:
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        case _:
            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4")