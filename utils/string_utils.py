def normalize_student_names(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("\n--- CHUẨN HÓA TÊN SINH VIÊN ---")
    for student in records:
        name = student["name"]
        name = " ".join(name.strip().split())
        name = name.title()
        student["name"] = name
        print(f"{student['student_id']}: {name}")
    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")