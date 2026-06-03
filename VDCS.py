students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def validate_score(score_input):
    try:
        score = float(score_input)
        if 0.0 <= score <= 10.0:
            return True
        return False
    except ValueError:
        return False

def find_student_by_id(student_list, student_id):
    for student in student_list:
        if student["student_id"] == student_id:
            return student
    return None

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    
    for index, student in enumerate(student_list, start=1):
        print(f"{index}. Mã: {student['student_id'].ljust(6)} | Tên: {student['name'].ljust(15)} | Toán: {str(student['math_score']).ljust(4)} | Anh: {student['english_score']}")

def add_student(student_list):
    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()
        if not student_id:
            print("[Lỗi]: Mã học viên không được để trống!")
            continue
        
        if find_student_by_id(student_list, student_id) is not None:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
            continue
        break

    while True:
        name = input("Nhập tên học viên: ").strip().title()
        if not name:
            print("Tên học viên không được để trống!")
            continue
        break

    while True:
        math_input = input("Nhập điểm Toán: ").strip()
        if validate_score(math_input):
            math_score = float(math_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    while True:
        english_input = input("Nhập điểm Tiếng Anh: ").strip()
        if validate_score(english_input):
            english_score = float(english_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    new_student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }
    student_list.append(new_student)
    print("Thêm học viên thành công!")

def update_score(student_list):
    search_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    
    student = find_student_by_id(student_list, search_id)
    if student is None:
        print(f"Không tìm thấy học viên mang mã [{search_id}]!")
        return

    while True:
        math_input = input("Nhập điểm Toán mới: ").strip()
        if validate_score(math_input):
            student["math_score"] = float(math_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    while True:
        english_input = input("Nhập điểm Tiếng Anh mới: ").strip()
        if validate_score(english_input):
            student["english_score"] = float(english_input)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    print("Cập nhật điểm thi thành công!")

def evaluate_students(student_list):
    if not student_list:
        print("Danh sách hiện tại không có học viên để đánh giá.")
        return

    for student in student_list:
        average_score = (student["math_score"] + student["english_score"]) / 2
        rank = get_rank(average_score)
        print(f"Mã: {student['student_id'].ljust(6)} | Tên: {student['name'].ljust(15)} | ĐTB: {str(round(average_score, 2)).ljust(5)} | Xếp loại: {rank}")

while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    match choice:
        case "1":
            display_students(students)
        case "2":
            add_student(students)
        case "3":
            update_score(students)
        case "4":
            evaluate_students(students)
        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")