while True:
    raw_data = input("Nhập dữ liệu đăng ký: ")

    parts = raw_data.split("|")

    if len(parts) != 4:
        print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
        continue

    full_name = parts[0].strip().title()
    course_name = parts[1].strip().title()
    student_code = parts[2].strip().upper()
    email = parts[3].strip().lower()

    if "@" not in email:
        print("Email không hợp lệ. Bỏ qua phiếu này")
        continue

    if len(student_code) < 5:
        print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
        continue

    print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
    print(f"Họ và tên: {full_name}")
    print(f"Khóa học: {course_name}")
    print(f"Mã học viên: {student_code}")
    print(f"Email: {email}")

    registration_id = f"{student_code}-{course_name.upper().replace(' ', '-')}"
    print(f"Mã xác nhận: {registration_id}")

    break