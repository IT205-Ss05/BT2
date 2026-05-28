# biến tính tổng ko được reset mỗi khi bắt đầu lặp qua 1 chi nhánh
# nên sẽ tính tổng toàn bộ học sinh của tất cả chi nhánh chứ ko phải tổng học sinh của từng chi nhánh
branch_number = int(input("Nhap so chi nhanh : "))
result = "======================================================== \n"

for branch in range(1,branch_number + 1):
    total_student_in_branch = 0
    class_number = int(input(f"Nhap so lớp cua chi nhanh {branch} : "))
    for classs in range(1,class_number + 1):
        student_in_class = int(input(f"Chi nhanh {branch} , lớp {classs} : "))
        total_student_in_branch += student_in_class
    result += f"Chi nhánh {branch} : {total_student_in_branch} học sinh \n"    

print(result)       