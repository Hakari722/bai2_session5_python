# PHÂN TÍCH LỖI CODE CŨ
# Code cũ viết như sau:
#
# total_students = 0
#
# for branch in range(1, branch_count + 1):
#
#     for classroom in range(1, class_count + 1):
#         total_students += student_count
#
#     print(total_students)
#
#
# LỖI:
# total_students được khai báo BÊN NGOÀI vòng lặp chi nhánh
#
# => Điều này làm biến total_students
# không được reset về 0 khi sang chi nhánh mới
#
# => Hệ thống sẽ cộng dồn:
# Chi nhánh sau + dữ liệu chi nhánh trước




# code đã sửa
branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))
for branch in range(1, branch_count + 1):

    print(f"\nChi nhánh {branch}")
    total_students = 0
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
    print(f"Chi nhánh {branch}: "f"{total_students} học viên")