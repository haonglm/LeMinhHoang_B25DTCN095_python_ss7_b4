num_tickets = int(input("Nhập số lượng phiếu đăng ký cần xử lý: "))

if num_tickets <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
    print("Chương trình kết thúc.")
else:
    for i in range(num_tickets):
        print(f"\n--- Nhập dữ liệu cho phiếu thứ {i + 1} ---")
        raw_ticket = input("Nhập chuỗi đăng ký (Họ tên | Tên khóa học | Mã HV | Email): ")
        fields = raw_ticket.split("|")

        if len(fields) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_id = fields[2].strip().upper()

        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        email = fields[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = " ".join(fields[0].split()).title()

        course_name = " ".join(fields[1].split()).title()

        clean_course_format = course_name.replace(" ", "-").upper()

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_id}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {f"{student_id}_{clean_course_format}"}")
        print("======================================")