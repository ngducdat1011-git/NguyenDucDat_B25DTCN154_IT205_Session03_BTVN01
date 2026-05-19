""" 
Nguyên nhân lỗi: biến total_budget được khởi tạo lại bằng 0 bên trong vòng lặp for. 
Điều này khiến mỗi lần chương trình lặp để nhập lương của một nhân viên mới, giá trị tổng trước đó đều bị xóa và đặt lại từ đầu. 
Vì vậy, chương trình không thể cộng dồn lương của nhiều nhân viên mà chỉ giữ lại giá trị lương của lần nhập cuối cùng. Đây là một lỗi logic rất phổ biến khi làm việc với vòng lặp và biến cộng dồn. 

"""

print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")


total_budget = 0

for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)
    salary = int(input("Nhập mức lương (VNĐ): "))
    total_budget = total_budget + salary

print("=== KẾT QUẢ ===")
print("TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")