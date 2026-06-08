# Phân tích Thiết kế Hàm
# Để hệ thống rõ ràng, ta chia thành các hàm chính và một số hàm phụ trợ:

# Hàm phụ trợ: calculate_average(student)
# Input: student (dictionary chứa điểm Toán, Lý, Hóa).

# Output: float (điểm trung bình).
# Luồng xử lý (Pseudocode):
# average = (student["math"] + student["physics"] + student["chemistry"]) / 3
# return average
# Hàm chính 1: display_grades(records)
# Input: records (list chứa các dictionary sinh viên).
# Output: In ra màn hình bảng điểm, không trả về giá trị.
# Luồng xử lý:

# if records rỗng:
#     print("Hệ thống chưa có dữ liệu sinh viên.")
# else:
#     duyệt từng student trong records:
#         avg = calculate_average(student)
#         rank = phân loại theo avg
#         in ra thông tin sinh viên + ĐTB + học lực
# Hàm chính 2: update_student_score(records)
# Input: records (list).
# Output: Cập nhật điểm trong records, in thông báo.
# Luồng xử lý:
# nhập student_id, chuẩn hóa (strip, upper)
# tìm student theo id:
#     nếu không thấy: báo lỗi
#     nếu thấy:
#         nhập môn cần sửa (1-3)
#         nhập điểm mới, kiểm tra hợp lệ (0-10, float)
#         nếu hợp lệ: cập nhật vào dict
#         in thông báo thành công
# Hàm chính 3: generate_report(records)
# Input: records (list).
# Output: In báo cáo thống kê.
# Luồng xử lý:

# if records rỗng:
#     print("Hệ thống chưa có dữ liệu sinh viên.")
# else:
#     total = len(records)
#     pass_count = số sinh viên có avg >= 5
#     fail_count = total - pass_count
#     tính % cho pass và fail
#     in báo cáo
# Hàm chính 4: find_valedictorian(records)
# Input: records (list).
# Output: In thông tin thủ khoa.
# Luồng xử lý:

# if records rỗng:
#     print("Hệ thống chưa có dữ liệu sinh viên.")
# else:
#     duyệt records, tính avg cho từng student
#     tìm student có avg cao nhất
#     in thông tin thủ khoa
student_records = [
    {"student_id": "SV001", "name": "Nguyễn Văn A", "math": 8.5, "physics": 7.0, "chemistry": 9.0},
    {"student_id": "SV002", "name": "Trần Thị B", "math": 4.0, "physics": 5.5, "chemistry": 5.0},
    {"student_id": "SV003", "name": "Lê Văn C", "math": 9.5, "physics": 9.0, "chemistry": 8.5}
]

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
        print("1. Xem bảng điểm và học lực")
        print("2. Cập nhật điểm thi sinh viên")
        print("3. Báo cáo thống kê (Đỗ/Trượt)")
        print("4. Tìm sinh viên Thủ khoa")
        print("5. Thoát chương trình")
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_grades(student_records)
        elif choice == "2":
            update_student_score(student_records)
        elif choice == "3":
            generate_report(student_records)
        elif choice == "4":
            find_valedictorian(student_records)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

def get_rank(avg):
    if avg >= 8.0:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("--- BẢNG ĐIỂM SINH VIÊN ---")
    for i, student in enumerate(records, start=1):
        avg = calculate_average(student)
        rank = get_rank(avg)
        print(f"{i}. [{student['student_id']}] {student['name']} | Toán: {student['math']} | Lý: {student['physics']} | Hóa: {student['chemistry']} | ĐTB: {avg:.2f} - {rank}")
    print("---------------------------")

def update_student_score(records):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    student = next((s for s in records if s["student_id"] == student_id), None)
    if not student:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return
    
    subject_choice = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ").strip()
    subjects = {"1": "math", "2": "physics", "3": "chemistry"}
    if subject_choice not in subjects:
        print("Lựa chọn không hợp lệ!")
        return
    
    try:
        new_score = float(input("Nhập điểm mới: "))
        if not (0 <= new_score <= 10):
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
            return
    except ValueError:
        print("Điểm số không hợp lệ. Vui lòng nhập số!")
        return
    
    subject_name = subjects[subject_choice]
    student[subject_name] = new_score
    print(f">> Đã cập nhật điểm {subject_name.capitalize()} của sinh viên '{student['name']}' thành {new_score}.")

def generate_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    total = len(records)
    pass_count = sum(1 for s in records if calculate_average(s) >= 5.0)
    fail_count = total - pass_count
    pass_rate = (pass_count / total) * 100
    fail_rate = (fail_count / total) * 100
    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {pass_count} sinh viên (Chiếm {pass_rate:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {fail_count} sinh viên (Chiếm {fail_rate:.2f}%)")
    print("----------------------")

def find_valedictorian(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    top_student = max(records, key=lambda s: calculate_average(s))
    avg = calculate_average(top_student)
    print("--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {top_student['name']} (Mã: {top_student['student_id']})")
    print(f" Điểm Trung Bình: {avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")
main()
